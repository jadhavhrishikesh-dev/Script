"""
Calibrate UT Bot for Polymarket BTC 5-min Up/Down markets, with a walk-forward test.

1. Data: Binance BTCUSDT 1m/3m/5m (DAYS), real Polymarket resolutions for every window,
   and the Up-token price ~10 s into each window (only exact ticks, no lookahead).
2. TRAIN (all but last TEST_DAYS): grid over timeframe x key x ATR x Heikin-Ashi x mode.
   Rank by win rate z-score (min bets), keep TOP_K.
3. TEST (last TEST_DAYS, never seen in training): for the TOP_K configs report win rate and
   P&L at real entry prices, unfiltered and with an edge filter:
       bet only if p_hat(train win rate) - entry_price >= margin
Educational only, not financial advice.
"""
import itertools, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests

sys.path.insert(0, os.path.dirname(__file__))
from ut_bot_backtest import klines, ut_bot, to_windows, log, GAMMA

OUT = "results/utbot"
os.makedirs(OUT, exist_ok=True)
DAYS = int(os.getenv("DAYS", "60"))
TEST_DAYS = float(os.getenv("TEST_DAYS", "14"))
TOP_K = int(os.getenv("TOP_K", "10"))
MIN_BETS = int(os.getenv("MIN_BETS", "400"))
PH_V2 = "https://data-api.polymarket.com/v2/prices-history"
CACHE = f"{OUT}/pm_windows_cache.csv"
S = requests.Session()


def pm_window(ts):
    t0 = int(ts.timestamp())
    for attempt in range(4):
        try:
            r = S.get(GAMMA, params={"slug": f"btc-updown-5m-{t0}"}, timeout=20)
            if r.status_code == 429:
                time.sleep(2 + 2 * attempt); continue
            ev = r.json()
            if not ev:
                return t0, np.nan, np.nan, "no_event"
            m = ev[0]["markets"][0]
            outs = [x.lower() for x in json.loads(m["outcomes"])]
            px = [float(x) for x in json.loads(m["outcomePrices"])]
            res = (1 if outs[int(np.argmax(px))] == "up" else -1) if max(px) >= 0.99 else np.nan
            up_px = np.nan
            toks = json.loads(m.get("clobTokenIds") or "[]")
            if toks:
                h = S.get(PH_V2, params=dict(token_id=toks[outs.index("up")], as_of=t0 + 10), timeout=20)
                d = h.json().get("data") if h.ok else None
                row = d[-1] if isinstance(d, list) and d else d
                if isinstance(row, dict) and row.get("price") is not None:
                    ts_, rs = int(row.get("timestamp", 0)), int(row.get("resolution_seconds") or 0)
                    # must be fully observed by t0+10 and not stale
                    if ts_ + rs <= t0 + 10 and ts_ >= t0 - 120:
                        up_px = float(row["price"])
            return t0, res, up_px, "ok"
        except Exception as e:
            err = repr(e)[:80]; time.sleep(1 + attempt)
    return t0, np.nan, np.nan, err


def polymarket(windows):
    have = pd.read_csv(CACHE) if os.path.exists(CACHE) else pd.DataFrame(columns=["t", "res", "up_px", "status"])
    done = set(have.loc[have.status == "ok", "t"].astype(int))
    todo = [w for w in windows if int(w.timestamp()) not in done]
    log(f"Polymarket: {len(done)} cached, fetching {len(todo)}")
    t = time.time()
    with ThreadPoolExecutor(8) as ex:
        new = list(ex.map(pm_window, todo))
    log(f"  fetched in {time.time()-t:.0f}s")
    df = pd.concat([have[have.status == "ok"], pd.DataFrame(new, columns=have.columns)])
    df = df.drop_duplicates("t", keep="last").sort_values("t")
    df.to_csv(CACHE, index=False)
    df.index = pd.to_datetime(df.t.astype("int64"), unit="s", utc=True)
    log("  status:", df.status.value_counts().head(5).to_dict())
    return df


def pnl(pred, truth, up_px):
    m = pd.DataFrame({"p": pred, "t": truth, "u": up_px}).dropna(subset=["p", "t"])
    m = m[m.p != 0]
    win = (m.p == m.t).astype(float)
    cost = np.where(m.p == 1, m.u, 1 - m.u)
    return m, win, pd.Series(cost, index=m.index)


def main():
    k = {tf: klines(tf, DAYS) for tf in ("1m", "3m", "5m")}
    windows = k["5m"].index
    pm = polymarket(windows)
    truth, up_px = pm.res.reindex(windows), pm.up_px.reindex(windows)
    split = windows[-1] - pd.Timedelta(days=TEST_DAYS)
    train, test = windows[windows <= split], windows[windows > split]
    log(f"train {train[0]} -> {train[-1]} ({len(train)})   test {test[0]} -> {test[-1]} ({len(test)})")
    log(f"resolved: train {truth[train].notna().sum()}  test {truth[test].notna().sum()}; "
        f"prices: train {up_px[train].notna().sum()}  test {up_px[test].notna().sum()}")

    # ---------------- grid on TRAIN
    rows, preds = [], {}
    grid = itertools.product(("1m", "3m", "5m"), (0.5, 1, 1.5, 2, 3), (5, 10, 14, 20), (False, True))
    for tf, key, atr, ha in grid:
        bar = pd.Timedelta(tf.replace("m", "min"))
        w = to_windows(ut_bot(k[tf], key, atr, ha), bar, windows)
        for mode, p in (("follow fresh", w.fresh), ("fade fresh", -w.fresh),
                        ("follow state", w.state), ("fade state", -w.state)):
            cfg = (tf, key, atr, ha, mode)
            preds[cfg] = p
            m, win, cost = pnl(p[train], truth[train], up_px[train])
            n = len(m)
            if n < MIN_BETS:
                continue
            wr = win.mean()
            okc = cost.notna()
            ev = (win[okc] - cost[okc]).mean() if okc.sum() > 50 else np.nan
            ev_t = ev / ((win[okc] - cost[okc]).std() / np.sqrt(okc.sum())) if okc.sum() > 50 else np.nan
            rows.append(dict(tf=tf, key=key, atr=atr, ha=ha, mode=mode, train_bets=n,
                             train_win=round(100 * wr, 2), train_z=round((wr - .5) / np.sqrt(.25 / n), 2),
                             train_ev_real=round(ev, 4) if ev == ev else np.nan,
                             train_ev_t=round(ev_t, 2) if ev_t == ev_t else np.nan, train_priced=int(okc.sum())))
    g = pd.DataFrame(rows)
    # rank by profit t-stat at real prices if most train windows have prices, else by win-rate z
    rank = "train_ev_t" if up_px[train].notna().mean() > 0.5 else "train_z"
    g = g.sort_values(rank, ascending=False)
    log(f"ranking by {rank}")
    g.to_csv(f"{OUT}/calibration_grid_train.csv", index=False)
    log(f"grid configs evaluated: {len(g)}")

    # ---------------- validate TOP_K on TEST
    out = []
    for _, r in g.head(TOP_K).iterrows():
        cfg = (r.tf, r.key, r.atr, r.ha, r["mode"])
        p_hat = r.train_win / 100
        m, win, cost = pnl(preds[cfg][test], truth[test], up_px[test])
        ok = cost.notna()
        for margin in (None, 0.0, 0.02, 0.05):
            sel = ok if margin is None else ok & (p_hat - cost >= margin)
            n = int(sel.sum())
            if n == 0:
                continue
            pl = win[sel] - cost[sel]
            se = pl.std(ddof=1) / np.sqrt(n) if n > 1 else np.nan
            out.append(dict(tf=r.tf, key=r.key, atr=r.atr, ha=r.ha, mode=r["mode"],
                            train_win=r.train_win, train_z=r.train_z,
                            filter="none" if margin is None else f"edge>={margin:.2f}",
                            test_bets=n, test_win=round(100 * win[sel].mean(), 2),
                            avg_entry=round(cost[sel].mean(), 3),
                            ev_per_share=round(pl.mean(), 4), t_stat=round(pl.mean() / se, 2) if se else np.nan,
                            total_pnl_1share=round(pl.sum(), 2)))
    t = pd.DataFrame(out)
    t.to_csv(f"{OUT}/calibration_test.csv", index=False)

    with open(f"{OUT}/calibration.md", "w") as f:
        f.write("# UT Bot calibration for Polymarket BTC 5-min (walk-forward)\n\n")
        f.write(f"Train: {train[0]} -> {train[-1]}  |  Test (unseen): {test[0]} -> {test[-1]}\n\n")
        f.write(f"Resolved windows train/test: {truth[train].notna().sum()}/{truth[test].notna().sum()}; "
                f"with entry price: {up_px[train].notna().sum()}/{up_px[test].notna().sum()}\n\n")
        f.write(f"Ranked by: {rank}\n\n")
        f.write(f"Grid: {len(preds)} configs, {len(g)} with >= {MIN_BETS} train bets\n\n")
        f.write("## Top train configs\n\n" + g.head(20).to_markdown(index=False) + "\n\n")
        f.write("## Out-of-sample test (real entry prices, no fees)\n\n" + t.to_markdown(index=False) + "\n")
    log(t.to_string())


if __name__ == "__main__":
    main()
