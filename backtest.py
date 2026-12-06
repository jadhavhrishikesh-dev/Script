"""
Gotobi / Tokyo-fix USDJPY + London EURUSD short - backtest on Dukascopy 1-minute bid/ask data.
Rules follow the "4 AIs build a trading strategy" video. Educational only, not financial advice.
"""
import os, sys
from datetime import date, datetime, timedelta, time as dtime
from zoneinfo import ZoneInfo
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATA, OUT = "data", "results"
os.makedirs(OUT, exist_ok=True)
START, END = date(2026, 6, 1), date(2026, 12, 5)   # inclusive trading dates
CAPITAL = 10_000.0
TKY, LDN, UTC = ZoneInfo("Asia/Tokyo"), ZoneInfo("Europe/London"), ZoneInfo("UTC")

# Japanese public holidays in the window (no Tokyo fix on these days)
JP_HOLIDAYS = {date(2026, 7, 20), date(2026, 8, 11), date(2026, 9, 21), date(2026, 9, 22),
               date(2026, 9, 23), date(2026, 10, 12), date(2026, 11, 3), date(2026, 11, 23)}

LOTS = {"gotobi_long": 1.7, "gotobi_short": 0.7, "london_short": 0.6}   # lots per $10k
STOP = {"gotobi_long": 0.005, "gotobi_short": 0.005, "london_short": 0.01}


def load(sym):
    frames = {}
    for p in ("bid", "ask"):
        path = os.path.join(DATA, f"{sym}_{p}.csv")
        df = pd.read_csv(path)
        df.columns = [c.lower() for c in df.columns]
        ts = df["timestamp"]
        ts = pd.to_datetime(ts, unit="ms", utc=True) if np.issubdtype(ts.dtype, np.number) else pd.to_datetime(ts, utc=True)
        if ts.dt.year.min() < 2000:   # guard against unit mix-ups
            ts = pd.to_datetime(df["timestamp"], unit="s", utc=True)
        df.index = ts
        frames[p] = df[["open", "high", "low", "close"]].add_prefix(p + "_")
    df = frames["bid"].join(frames["ask"], how="inner").sort_index()
    print(f"{sym}: {len(df)} bars {df.index[0]} -> {df.index[-1]}")
    return df


def bar_at(df, t):
    """first 1-min bar at/after t, within 5 minutes"""
    i = df.index.searchsorted(t)
    if i < len(df) and df.index[i] < t + pd.Timedelta(minutes=5):
        return df.iloc[i]
    return None


def run_trade(df, t_in, t_out, side, stop_pct, sym, leg):
    e = bar_at(df, t_in)
    x = bar_at(df, t_out)
    if e is None or x is None:
        return None
    if side == "long":
        entry = e["ask_open"]; stop = entry * (1 - stop_pct)
    else:
        entry = e["bid_open"]; stop = entry * (1 + stop_pct)
    spread = e["ask_open"] - e["bid_open"]
    w = df[(df.index >= t_in) & (df.index < t_out)]
    exit_px, reason = None, "time"
    for _, b in w.iterrows():
        if side == "long" and b["bid_low"] <= stop:
            exit_px, reason = min(stop, b["bid_open"]), "stop"; break
        if side == "short" and b["ask_high"] >= stop:
            exit_px, reason = max(stop, b["ask_open"]), "stop"; break
    if exit_px is None:
        exit_px = x["bid_open"] if side == "long" else x["ask_open"]
    move = (exit_px - entry) if side == "long" else (entry - exit_px)     # quote ccy per base unit
    mid_move = ((x["bid_open"] + x["ask_open"]) / 2 - (e["bid_open"] + e["ask_open"]) / 2) * (1 if side == "long" else -1)
    pip = 0.01 if sym == "usdjpy" else 0.0001
    to_usd = (1 / exit_px) if sym == "usdjpy" else 1.0                      # USDJPY P&L is in JPY
    return dict(leg=leg, sym=sym, side=side, entry_time=t_in, exit_time=t_out, entry=entry, exit=exit_px,
                reason=reason, pnl_usd_per_unit=move * to_usd, pips=move / pip,
                mid_pips=(mid_move / pip) if reason == "time" else move / pip, spread_pips=spread / pip)


def is_goto(d, month_days):
    return d <= month_days and d % 5 == 0 and d <= 30


def gotobi_days():
    days, d = [], START
    while d <= END:
        if d.weekday() < 5 and d not in JP_HOLIDAYS:
            md = (date(d.year + (d.month == 12), d.month % 12 + 1, 1) - timedelta(days=1)).day
            g = is_goto(d.day, md) or (d.weekday() == 4 and (is_goto(d.day + 1, md) or is_goto(d.day + 2, md)))
            if g:
                days.append(d)
        d += timedelta(days=1)
    return days


def at(d, hh, mm, tz):
    return pd.Timestamp(datetime.combine(d, dtime(hh, mm), tzinfo=tz)).tz_convert(UTC)


def simulate(trades, comm_per_lot):
    """one $10k account, compounding; size from equity at entry"""
    eq, rows = CAPITAL, []
    for t in sorted(trades, key=lambda r: r["entry_time"]):
        units = round(LOTS[t["leg"]] * 100_000 * eq / 10_000)
        comm = 2 * comm_per_lot * units / 100_000
        pnl = t["pnl_usd_per_unit"] * units - comm
        eq += pnl
        rows.append({**t, "units": units, "commission": comm, "pnl_usd": pnl, "equity": eq})
    return pd.DataFrame(rows)


def stats(df, name):
    if df.empty:
        return dict(name=name, trades=0)
    eq = np.concatenate([[CAPITAL], df["equity"].values])
    peak = np.maximum.accumulate(eq)
    dd = ((peak - eq) / peak).max()
    ret = eq[-1] / CAPITAL - 1
    yrs = (END - START).days / 365.25
    ann = (eq[-1] / CAPITAL) ** (1 / yrs) - 1 if eq[-1] > 0 else -1
    wins, losses = df.loc[df.pnl_usd > 0, "pnl_usd"].sum(), -df.loc[df.pnl_usd < 0, "pnl_usd"].sum()
    return dict(name=name, trades=len(df), end_equity=round(eq[-1], 2), return_pct=round(100 * ret, 2),
                annualised_pct=round(100 * ann, 1), max_dd_pct=round(100 * dd, 2),
                calmar_annualised=round(ann / dd, 2) if dd > 0 else None,
                win_rate_pct=round(100 * (df.pnl_usd > 0).mean(), 1),
                profit_factor=round(wins / losses, 2) if losses > 0 else None,
                avg_gross_mid_pips=round(df["mid_pips"].mean(), 2),
                avg_net_pips_after_spread=round(df["pips"].mean(), 2),
                avg_spread_pips=round(df["spread_pips"].mean(), 2),
                stops_hit=int((df.reason == "stop").sum()),
                commission_usd=round(df["commission"].sum(), 2))


def main():
    jpy, eur = load("usdjpy"), load("eurusd")
    trades = {"gotobi_long": [], "gotobi_short": [], "london_short_9am": [], "london_short_1am": []}
    gd = gotobi_days()
    print("Gotobi days:", len(gd), [str(x) for x in gd])
    for d in gd:
        t = run_trade(jpy, at(d, 9, 30, TKY), at(d, 9, 55, TKY), "long", STOP["gotobi_long"], "usdjpy", "gotobi_long")
        if t: trades["gotobi_long"].append(t)
        t = run_trade(jpy, at(d, 9, 55, TKY), at(d, 10, 30, TKY), "short", STOP["gotobi_short"], "usdjpy", "gotobi_short")
        if t: trades["gotobi_short"].append(t)
    d = START
    while d <= END:
        if d.weekday() < 5:
            for hh, key in ((9, "london_short_9am"), (1, "london_short_1am")):
                t = run_trade(eur, at(d, hh, 0, LDN), at(d, 13, 0, LDN), "short", STOP["london_short"], "eurusd", "london_short")
                if t: trades[key].append(t)
        d += timedelta(days=1)

    books = {
        "Gotobi long only": trades["gotobi_long"],
        "Gotobi short only": trades["gotobi_short"],
        "Gotobi long+short": trades["gotobi_long"] + trades["gotobi_short"],
        "London EURUSD short 9am": trades["london_short_9am"],
        "London EURUSD short 1am": trades["london_short_1am"],
        "FULL STRATEGY (Gotobi + London 9am)": trades["gotobi_long"] + trades["gotobi_short"] + trades["london_short_9am"],
    }
    out = []
    sims = {}
    for comm in (3.5, 7.0):
        for name, tr in books.items():
            sim = simulate(tr, comm)
            sims[(name, comm)] = sim
            out.append({"commission_per_lot_side": comm, **stats(sim, name)})
    res = pd.DataFrame(out)
    res.to_csv(f"{OUT}/summary.csv", index=False)

    full = sims[("FULL STRATEGY (Gotobi + London 9am)", 3.5)]
    full.to_csv(f"{OUT}/trades_full_strategy.csv", index=False)
    sims[("Gotobi long+short", 3.5)].to_csv(f"{OUT}/trades_gotobi.csv", index=False)
    monthly = full.assign(month=pd.to_datetime(full.exit_time).dt.strftime("%Y-%m")).groupby(["month", "leg"])["pnl_usd"].sum().unstack().round(0)
    monthly["total"] = monthly.sum(axis=1)
    monthly.to_csv(f"{OUT}/monthly_pnl.csv")

    fig, ax = plt.subplots(figsize=(10, 5))
    for name in ("FULL STRATEGY (Gotobi + London 9am)", "Gotobi long+short", "London EURUSD short 9am"):
        for comm, ls in ((3.5, "-"), (7.0, "--")):
            s = sims[(name, comm)]
            if not s.empty:
                ax.plot(pd.to_datetime(s.exit_time), s.equity, ls, label=f"{name} (${comm}/lot)")
    ax.axhline(CAPITAL, color="grey", lw=0.8)
    ax.set_title("Equity, $10,000 start (Dukascopy 1-min bid/ask)")
    ax.legend(fontsize=7); ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(f"{OUT}/equity.png", dpi=130)

    with open(f"{OUT}/summary.md", "w") as f:
        f.write(f"# Backtest {START} to {END}\n\n")
        f.write(res.to_string(index=False))
        f.write("\n\n## Monthly P&L, full strategy ($3.50/lot)\n\n" + monthly.to_string() + "\n")
    print(res.to_string(index=False))
    print(monthly.to_string())


if __name__ == "__main__":
    main()
