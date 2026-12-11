"""
UT Bot Alerts (Pine v4, key=1, ATR=10) ported to Python and tested as a predictor
for Polymarket "Bitcoin Up or Down - 5 minute" markets.

- Price data: Binance BTCUSDT spot klines (data-api.binance.vision public mirror).
- Truth (proxy): Binance 5m candle, Up if close >= open, for all windows in the period.
- Truth (real):  actual Polymarket resolutions for the last PM_DAYS, plus the Up token's
                 traded price at the start of each window (real entry price).
- Timing: a signal from a bar that CLOSES at or before window start T, and after T-5min,
          is used to bet on the window [T, T+5min). No lookahead.
Educational only, not financial advice.
"""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests

OUT = "results/utbot"
os.makedirs(OUT, exist_ok=True)
DAYS = int(os.getenv("DAYS", "60"))
PM_DAYS = float(os.getenv("PM_DAYS", "7"))
BINANCE = "https://data-api.binance.vision/api/v3/klines"
GAMMA = "https://gamma-api.polymarket.com/events"
CLOB_HIST = "https://clob.polymarket.com/prices-history"
TRADES = "https://data-api.polymarket.com/trades"
DEBUG, DEBUG_TS = True, None
S = requests.Session()


def log(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ data
def klines(interval, days):
    end = int(time.time() * 1000) // 300_000 * 300_000
    start = end - days * 86_400_000
    rows = []
    while start < end:
        r = S.get(BINANCE, params=dict(symbol="BTCUSDT", interval=interval, startTime=start,
                                        endTime=end - 1, limit=1000), timeout=30)
        r.raise_for_status()
        b = r.json()
        if not b:
            break
        rows += b
        start = b[-1][0] + 1
    df = pd.DataFrame(rows).iloc[:, :5]
    df.columns = ["t", "o", "h", "l", "c"]
    df = df.astype(float)
    df.index = pd.to_datetime(df.pop("t").astype("int64"), unit="ms", utc=True)
    df = df[~df.index.duplicated()].sort_index()
    log(f"{interval}: {len(df)} bars {df.index[0]} -> {df.index[-1]}")
    return df


# ------------------------------------------------------------------ indicator
def rma_atr(h, l, c, n):
    pc = np.r_[np.nan, c[:-1]]
    tr = np.nanmax(np.vstack([h - l, np.abs(h - pc), np.abs(l - pc)]), axis=0)
    atr = np.full(len(tr), np.nan)
    atr[n - 1] = tr[:n].mean()
    for i in range(n, len(tr)):
        atr[i] = (tr[i] + (n - 1) * atr[i - 1]) / n
    return atr


def ut_bot(df, key=1.0, period=10, ha=False):
    o, h, l, c = (df[k].values for k in "ohlc")
    src = c
    if ha:
        src = (o + h + l + c) / 4
    nloss = key * rma_atr(h, l, c, period)
    n = len(c)
    stop = np.zeros(n)
    prev = 0.0
    for i in range(n):
        s, s1, nl = src[i], (src[i - 1] if i else np.nan), nloss[i]
        if np.isnan(nl):
            stop[i] = 0.0; prev = 0.0; continue
        if s > prev and s1 > prev:
            stop[i] = max(prev, s - nl)
        elif s < prev and s1 < prev:
            stop[i] = min(prev, s + nl)
        elif s > prev:
            stop[i] = s - nl
        else:
            stop[i] = s + nl
        prev = stop[i]
    srcs, stops = pd.Series(src, df.index), pd.Series(stop, df.index)
    buy = (srcs > stops) & (srcs.shift() <= stops.shift())
    sell = (srcs < stops) & (srcs.shift() >= stops.shift())
    out = pd.DataFrame({"fresh": np.where(buy, 1, np.where(sell, -1, 0)),
                        "state": np.where(srcs > stops, 1, np.where(srcs < stops, -1, 0))},
                       index=df.index).iloc[period + 1:]
    return out


def to_windows(sig, bar, windows):
    """Map bar-close-time signals to the window that starts at/after them (within 5 min)."""
    s = sig.copy()
    s.index = s.index + bar                                   # close time
    wstart = s.index.ceil("5min")
    fresh = s["fresh"].replace(0, np.nan).groupby(wstart).last().fillna(0)
    state = s["state"].groupby(wstart).last()
    return pd.DataFrame({"fresh": fresh, "state": state}).reindex(windows).fillna(0).astype(int)


# ------------------------------------------------------------------ polymarket
def pm_window(ts):
    slug = f"btc-updown-5m-{int(ts.timestamp())}"
    for attempt in range(3):
        try:
            ev = S.get(GAMMA, params={"slug": slug}, timeout=20).json()
            if not ev:
                return ts, None, None, "no_event"
            m = ev[0]["markets"][0]
            outs = [x.lower() for x in json.loads(m["outcomes"])]
            px = [float(x) for x in json.loads(m["outcomePrices"])]
            toks = json.loads(m.get("clobTokenIds") or "[]")
            if DEBUG and ts == DEBUG_TS:
                log("DEBUG market", {k: m[k] for k in m if k in ("conditionId","clobTokenIds","outcomes","outcomePrices","startDate","endDate","eventStartTime")})
            res = None
            if max(px) >= 0.99:
                res = 1 if outs[int(np.argmax(px))] == "up" else -1
            up_px, src = None, ""
            t0 = int(ts.timestamp())
            if toks:
                up_tok = toks[outs.index("up")]
                for params in (dict(startTs=t0 - 300, endTs=t0 + 300, fidelity=1),
                               dict(interval="max", fidelity=1)):
                    hr = S.get(CLOB_HIST, params=dict(market=up_tok, **params), timeout=20)
                    if DEBUG and ts == DEBUG_TS:
                        log("DEBUG prices-history", params, hr.status_code, hr.text[:400])
                    h = hr.json().get("history", []) if hr.ok else []
                    # price in force during the first 30 s of the window
                    h = [p for p in h if p["t"] <= t0 + 30]
                    if h:
                        up_px, src = float(h[-1]["p"]), "clob"; break
            if up_px is None and m.get("conditionId"):
                tr = S.get(TRADES, params=dict(market=m["conditionId"], limit=500), timeout=20)
                if DEBUG and ts == DEBUG_TS:
                    log("DEBUG trades", tr.status_code, tr.text[:600])
                trades = tr.json() if tr.ok else []
                # trades in the first 30 s of the window, converted to Up-token price
                ups = []
                for t in trades if isinstance(trades, list) else []:
                    tt = int(t.get("timestamp", 0))
                    if t0 <= tt <= t0 + 30:
                        p = float(t["price"])
                        ups.append(p if str(t.get("outcome", "")).lower() == "up" else 1 - p)
                if ups:
                    up_px, src = float(np.median(ups)), "trades"
            return ts, res, up_px, "ok" + (":" + src if src else "")
        except Exception as e:
            err = repr(e)[:120]
            time.sleep(1 + attempt)
    return ts, None, None, err


# ------------------------------------------------------------------ evaluation
def evaluate(pred, truth, up_px=None):
    m = pd.DataFrame({"p": pred, "t": truth}).dropna()
    m = m[m.p != 0]
    n = len(m)
    if not n:
        return dict(bets=0)
    win = (m.p == m.t)
    wr = win.mean()
    se = np.sqrt(wr * (1 - wr) / n)
    r = dict(bets=n, win_rate=round(100 * wr, 2), ci95=round(196 * se, 2),
             z_vs_50=round((wr - 0.5) / np.sqrt(0.25 / n), 2),
             ev_at_0_50=round(wr - 0.50, 4), ev_at_0_52=round(wr - 0.52, 4))
    if up_px is not None:
        px = up_px.reindex(m.index)
        ok = px.notna()
        if ok.sum():
            cost = np.where(m.p[ok] == 1, px[ok], 1 - px[ok])
            pnl = win[ok].astype(float) - cost
            r.update(bets_with_price=int(ok.sum()), avg_entry=round(float(cost.mean()), 3),
                     ev_real_price=round(float(pnl.mean()), 4), total_pnl_1share=round(float(pnl.sum()), 2))
    return r


def main():
    k5 = klines("5m", DAYS)
    k1 = klines("1m", DAYS)
    windows = k5.index
    truth = pd.Series(np.where(k5.c >= k5.o, 1, -1), index=windows)
    log(f"windows={len(windows)}  base Up rate={100*(truth==1).mean():.2f}%")

    configs = []
    for tf, df, bar in (("5m", k5, pd.Timedelta("5min")), ("1m", k1, pd.Timedelta("1min"))):
        for key in (1, 2, 3):
            for ha in (False, True):
                configs.append((tf, key, ha, to_windows(ut_bot(df, key, 10, ha), bar, windows)))

    # Real Polymarket truth for the last PM_DAYS
    pm_n = int(PM_DAYS * 288)
    pm_ts = windows[-pm_n:]
    global DEBUG_TS
    DEBUG_TS = pm_ts[0]
    log(f"Fetching {len(pm_ts)} Polymarket windows...")
    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(pm_window, pm_ts))
    pm = pd.DataFrame(res, columns=["t", "res", "up_px", "status"]).set_index("t")
    pm.to_csv(f"{OUT}/polymarket_windows.csv")
    log("PM status counts:", pm.status.value_counts().to_dict())
    pm_truth = pm.res.dropna()
    up_px = pm.up_px.dropna()
    agree = (truth.reindex(pm_truth.index) == pm_truth).mean() if len(pm_truth) else float("nan")

    rows = []
    def add(name, tf, key, ha, pred):
        r1 = evaluate(pred, truth)
        rows.append(dict(strategy=name, tf=tf, key=key, ha=ha, truth="Binance proxy, all days", **r1))
        if len(pm_truth):
            r2 = evaluate(pred, pm_truth, up_px)
            rows.append(dict(strategy=name, tf=tf, key=key, ha=ha, truth=f"REAL Polymarket, last {PM_DAYS:g}d", **r2))

    for tf, key, ha, w in configs:
        add("UT fresh Buy/Sell", tf, key, ha, w.fresh)
        add("UT trend state", tf, key, ha, w.state)
        add("UT fresh, faded", tf, key, ha, -w.fresh)
    # Baselines
    prev = truth.shift(1)
    add("Baseline: repeat last window", "5m", "-", "-", prev)
    add("Baseline: always Up", "5m", "-", "-", pd.Series(1, index=windows))

    out = pd.DataFrame(rows)
    out.to_csv(f"{OUT}/summary.csv", index=False)
    with open(f"{OUT}/summary.md", "w") as f:
        f.write(f"# UT Bot vs Polymarket BTC 5-min\n\nPeriod: {windows[0]} -> {windows[-1]} ({DAYS}d)\n\n")
        f.write(f"Windows: {len(windows)}, base Up rate {100*(truth==1).mean():.2f}%\n\n")
        f.write(f"Real Polymarket windows resolved: {len(pm_truth)} of {len(pm_ts)}; "
                f"Binance-proxy agreement with real resolution: {100*agree:.2f}%\n")
        f.write(f"Windows with Up-token start price: {len(up_px)}; median Up price {up_px.median() if len(up_px) else float('nan'):.3f}\n\n")
        f.write(out.to_markdown(index=False))
    log(out.to_string())


if __name__ == "__main__":
    main()
