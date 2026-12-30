"""Revision 1 figures and tables for the manuscript (run from the repository root; no solver).
Reads results/revision/ and writes PDFs, PNGs and .tex tables to figures_out/.
Usage: python revision1/tools/make_rev1_figures.py [month] [split] [ac] [rescue] ... (no argument: all available)."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path.cwd()
REV = ROOT / "results" / "revision"
FIG, TAB = ROOT / "figures_out", ROOT / "figures_out"
FIG.mkdir(exist_ok=True)
mpl.rcParams.update({"font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "legend.fontsize": 7, "xtick.labelsize": 7.5,
                     "ytick.labelsize": 7.5, "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False})
OI = dict(black="#000000", orange="#E69F00", sky="#56B4E9", green="#009E73", blue="#0072B2", vermillion="#D55E00", purple="#CC79A7", grey="#999999")
PLAN = {"F0s": ("cheapest roster (F0 spread)", OI["vermillion"], "--"), "M1": ("depots alone (M1)", OI["grey"], "-."),
        "F1": ("coordinated timing (F1)", OI["blue"], "-"), "F3": ("F1 + school-bus V2G (F3)", OI["green"], "-")}
W2 = 7.0
OVERAGE = 3.44            # $/kW above the subscribed level, PG&E BEV-2-P (paper Sec. 3.1.1)
SUBS = ["p13uhs4_1247", "p13uhs5_1247", "p20uhs2_1247", "p20uhs3_1247"]


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(FIG / f"{name}.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig); print("wrote", FIG / f"{name}.pdf")


def label(ax, letter):
    ax.text(0.0, 1.03, f"({letter})", transform=ax.transAxes, weight="bold", va="bottom", ha="left", fontsize=8)


def month():
    B = REV / "WP2_billing"
    sub = pd.read_csv(B / "A_month_rows_F1.csv")[[f"subscribed_kw[{s}]" for s in SUBS]].iloc[0].to_dict()
    bills = pd.read_csv(B / "A_monthly_bills.csv", index_col=0)
    fig, ax = plt.subplots(1, 3, figsize=(W2, 2.35), gridspec_kw=dict(wspace=0.38))
    rows = {}
    for lv in PLAN:
        d = pd.read_csv(B / f"A_month_rows_{lv}.csv"); d["day"] = np.arange(1, len(d) + 1); rows[lv] = d
        run = {s: d[f"peak_import_kw[{s}]"].cummax() for s in SUBS}
        to_date = (d.fleet_cost - d.overage).cumsum() + sum(OVERAGE * np.maximum(0, run[s] - sub[f"subscribed_kw[{s}]"]) for s in SUBS)
        assert abs(to_date.iloc[-1] - bills.loc[lv, "total"]) < 1.0, (lv, to_date.iloc[-1], bills.loc[lv, "total"])
        name, c, ls = PLAN[lv]
        ax[0].plot(d.day, run["p20uhs2_1247"] / 1e3, color=c, ls=ls, lw=1.3, label=name)
        ax[1].plot(d.day, to_date / 1e3, color=c, ls=ls, lw=1.3)
    ax[0].axhline(sub["subscribed_kw[p20uhs2_1247]"] / 1e3, color="k", lw=0.7, ls=":")
    ax[0].text(31, sub["subscribed_kw[p20uhs2_1247]"] / 1e3, "subscribed", ha="right", va="bottom", fontsize=6.5)
    ax[0].set(xlabel="day of October 2018", ylabel="running monthly peak, p20uhs2 (MW)", xlim=(1, 31))
    ax[1].set(xlabel="day of October 2018", ylabel="fleet bill to date (k\\$)", xlim=(1, 31))
    ax[0].text(31, sub["subscribed_kw[p20uhs2_1247]"] / 1e3 - 0.08, "F1 and F3 stay at it", ha="right", va="top", fontsize=6.3, color=OI["blue"])
    ax[0].legend(loc="center right", bbox_to_anchor=(1.0, 0.66), frameon=False, fontsize=6.3)
    h = pd.read_csv(B / "E_billing_horizon.csv")
    for day, c, nm in (("fall_school", OI["blue"], "base day"), ("fall_peak", OI["vermillion"], "peak day")):
        g = h[h.day == day]
        ax[2].plot(g.overage_spread_over_days, g.saving_pct, marker="o", ms=3, color=c, lw=1.2, label=nm)
    month_pct = 100 * (1 - bills.loc["F1", "total"] / bills.loc["F0s", "total"])
    ax[2].axhline(month_pct, color="k", lw=0.7, ls=":")
    ax[2].text(2, month_pct - 1.5, f"October run: {month_pct:.0f}%", ha="left", va="top", fontsize=6.5)
    ax[2].set(xlabel="days sharing the overage", ylabel="F1 saving vs roster (%)", ylim=(0, 80), xlim=(0, 31))
    ax[2].legend(frameon=False, loc="upper right")
    for a, l in zip(ax, "abc"):
        label(a, l)
    save(fig, "fig_rev1_month")
    # table
    order = [("F0s", "Cheapest fixed roster (F0 spread)"), ("F0", "Fixed roster, timer (F0)"), ("F0a", "Fixed roster, on arrival"),
             ("M1", "Each operator alone on its own depot bill (M1)"), ("M2h", "M1 with hourly connection limits (M2)"),
             ("F1", "Coordinated timing (F1)"), ("F3", "Coordinated timing and school-bus V2G (F3)")]
    lines = [r"\begin{widetable}[t]", r"\centering", r"\caption{October 2018 fleet bill by plan (31 days; energy, fees and the substation overage settled on the month's peak). Savings are against the cheapest roster and against M1. Days over: days on which a branch exceeds its rating; worst loading: highest branch loading of the month.}\label{tab:month}",
             r"\footnotesize", r"\resizebox{\textwidth}{!}{%", r"\begin{tabular}{lrrrrrr}", r"\toprule",
             r"Plan & Total (\$) & Overage (\$) & \multicolumn{2}{c}{Saving vs} & Days & Worst \\", r"& & & F0s & M1 & over & loading \\", r"\midrule"]
    for lv, nm in order:
        f = f"A_month_rows_{lv}.csv"; d = pd.read_csv(B / f)
        tot, ov = bills.loc[lv, "total"], bills.loc[lv, "overage"]
        v0 = 100 * (1 - tot / bills.loc["F0s", "total"]) + 0.0; v1 = 100 * (1 - tot / bills.loc["M1", "total"]) + 0.0
        fmt = lambda x: '0' if abs(x) < 0.05 else f'{x:+.1f}\\%'
        lines.append(f"{nm} & {tot:,.0f} & {ov:,.0f} & {fmt(v0)} & {fmt(v1)} & {(d.rho_max > 1 + 1e-6).sum()} & {d.rho_max.max():.2f} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}}", r"\end{widetable}"]
    (TAB / "tab_rev1_month.tex").write_text("\n".join(lines) + "\n", encoding="utf-8"); print("wrote", TAB / "tab_rev1_month.tex")


def split():
    d = pd.read_csv(REV / "WP6_allocation" / "shapley_split_corrected.csv")
    rows = [("fall_school", "F1", "Base day, F1"), ("fall_school", "F3", "Base day, F3"), ("fall_peak", "F1", "Peak day, F1"), ("fall_peak", "F3", "Peak day, F3")]
    L = [r"\begin{table}[t]", r"\centering",
         r"\caption{Saving of coordination against M1 (each operator alone on its own depot bill), \$/day, and its Shapley split among the operators; in brackets the saving an operator gets by joining the coordinator alone. Differences below about \$80/day are within solver tolerance.}\label{tab:split}",
         r"\small", r"\begin{tabular}{lrrrrr}", r"\toprule",
         r"Day, level & M1 cost & Saving & Transit & School buses & Trucks \\", r"\midrule"]
    f = lambda x: f"{x:,.0f}" if abs(x) >= 0.5 else "0"
    for day, lv, nm in rows:
        g = d[(d.day == day) & (d.level == lv)].set_index("operator")
        cell = lambda op: f"{f(g.loc[op, 'shapley_saving'])} ({f(g.loc[op, 'saving_alone'])})"
        L.append(f"{nm} & {g.loc['ALL', 'm1']:,.0f} & {f(g.loc['ALL', 'shapley_saving'])} & {cell('TRANSIT')} & {cell('SCHOOL')} & {cell('TRUCK')} \\\\")
    L += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
    (TAB / "tab_rev1_split.tex").write_text("\n".join(L) + "\n", encoding="utf-8"); print("wrote", TAB / "tab_rev1_split.tex")


def rescue():
    W = REV / "WP5_resilience"
    pb = pd.read_csv(W / "paper_rescue_bounds.csv")
    paper = {int(r.case[-2:]): int(r["count"]) for _, r in pb.iterrows() if r.case.startswith("C4a/cap")}
    other = {125: {}, 60: {}}
    for f in ("rescue_summary.csv", "F_cap_limits_by_rating.csv"):
        d = pd.read_csv(W / f)
        for _, r in d.iterrows():
            if not str(r.key).startswith("S3_cap") or str(r.rating_kw) == "paper":
                continue
            cap, kw = int(str(r.key)[-2:]), int(float(r.rating_kw))
            other[kw][cap] = int(r.fewest) if r.plan_with_all and r.path_all == "hard" and r.fewest == r.fewest else None
    series = [("250 kW trucks / 150 kW transit (base)", paper, OI["blue"], "o"), ("125 kW", other[125], OI["green"], "s"), ("60 kW", other[60], OI["vermillion"], "D")]
    fig, ax = plt.subplots(figsize=(3.6, 2.5))
    for nm, m, c, mk in series:
        caps = sorted(m, reverse=True)
        xs = [100 - k for k in caps if m[k] is not None]; ys = [m[k] for k in caps if m[k] is not None]
        ax.plot(xs, ys, marker=mk, ms=4, color=c, lw=1.2, label=nm)
        none = [k for k in caps if m[k] is None]
        if none:                                   # the first cap without a plan (deeper caps have none either)
            ax.plot(100 - max(none), 15.5, marker="x", ms=6, color=c, mew=1.5)
    ax.axhline(14.9, color=OI["grey"], lw=0.5, ls=":")
    ax.text(0.75, 15.5, "no plan:", fontsize=6.5, va="center", ha="left", color="k")
    ax.set(xlabel="cap below the no-fleet peak of p20uhs2 (%)", ylabel="fewest bidirectional vehicles", xticks=range(1, 8), xlim=(0.6, 7.4), ylim=(0, 16.5))
    ax.legend(frameon=False, loc=(0.02, 0.52), fontsize=6.5, title="export rating", title_fontsize=6.5, alignment="left")
    save(fig, "fig_rev1_rescue_rating")


def forecast():
    d = pd.read_csv(REV / "WP3_forecast" / "forecast_summary.csv")
    a = pd.read_csv(REV / "WP3_forecast" / "A_margin_plans.csv")
    DAY = {"fall_school": "Base", "fall_peak_growth": "Peak + growth"}
    PLAN = {"N": "day-ahead plan", "R1": "margins R1", "R2": "margins R2$^{a}$"}
    L = [r"\begin{widetable}[t]", r"\centering",
         r"\caption{Day-ahead plans replayed with their charging fixed on 30 sampled actual days per day type. Overloaded: share of days with a line above its rating; loading: mean and worst of the daily worst; $U$: shortfall against the normal readiness and floor (mean; trips are still driven); regret: replayed cost minus the cost of a plan made with perfect knowledge of that day (mean), with the overage billed in full on the day. Planned: extra planned cost of the margins.}\label{tab:forecast}",
         r"\footnotesize", r"\resizebox{\textwidth}{!}{%", r"\begin{tabular}{llrrrrr}", r"\toprule",
         r"Day, level & Plan & Planned (\$) & Overloaded & Loading & $U$ (kWh) & Regret (\$) \\", r"\midrule"]
    for day in ("fall_school", "fall_peak_growth"):
        for lv in ("F1", "F3"):
            for pl in ("N", "R1", "R2"):
                r = d[(d.day == day) & (d.level == lv) & (d.plan == pl)].iloc[0]
                if pl == "N":
                    planned = "0"
                else:
                    q = a[(a.day == day) & (a.level == lv) & (a.plan == pl)].iloc[0]
                    planned = f"{q.planned_extra:+,.0f}" if q.path == "hard" else "fallback"
                first = f"{DAY[day]}, {lv}" if pl == "N" else ""
                L.append(f"{first} & {PLAN[pl]} & {planned} & {100 * r.overloaded_share:.0f}\\% & {r.rho_mean:.3f} / {r.rho_max:.3f} & {r.unserved_kwh_mean:,.0f} & {r.regret_mean:,.0f} \\\\")
            L.append(r"\addlinespace")
    L[-1] = r"\bottomrule"
    L += [r"\end{tabular}}", r"\par\smallskip\footnotesize $^{a}$Hard targets infeasible with these margins; planned on the fallback, which ends the day lower.", r"\end{widetable}"]
    (TAB / "tab_rev1_forecast.tex").write_text("\n".join(L) + "\n", encoding="utf-8"); print("wrote", TAB / "tab_rev1_forecast.tex")


JOBS = dict(month=month, split=split, rescue=rescue, forecast=forecast)
if __name__ == "__main__":
    for j in (sys.argv[1:] or JOBS):
        JOBS[j]()
