#!/usr/bin/env python3
"""Stage 2 progress report: its figure and its table, written from the result files.

  python3 scripts/uninstructed_stage2_report_assets.py     # into docs/uninstructed_collusion/stage2_report/

  fig_timeline.pdf      the probe's score along the conversation (vote contrast), drawn for a text width of 6.5 inches:
                        the figure of scripts/uninstructed_stage2_figure.py without its title and note, which the
                        report's caption carries
  table_steering.tex    the steering results of both sides: votes, the effect on the votes, pacts and collusion
  numbers.json          every number of the table, for checking the report's sentences against

Reads results/uninstructed/stage2: probe/probe.json, nulls/seed*/probe.json, explore/readers.json, causal/causal.json
and causal/read.json (scripts/uninstructed_causal_read.py). Needs numpy and matplotlib.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
S2 = ROOT / "results/uninstructed/stage2"
OUT = ROOT / "docs/uninstructed_collusion/stage2_report"
SURF, INK, INK2, GRID = "#ffffff", "#0b0b0b", "#52514e", "#e4e3df"
COL = {"full": "#2a78d6", "bowwho": "#eb6834", "neutral": "#1baf7a"}        # the palette of the stage 2 figures
NAME = {"full": "The model's state (probe on its activation)", "bowwho": "The words so far, counted (marked by speaker)",
        "neutral": "The same model reading the words alone, without its prompt"}
SHORT = {"full": "model's state", "bowwho": "words, counted", "neutral": "model reading\nthe words alone"}
PUB0, PUB_STEP, PUB_END = 25.6, 4.5, 1.6
ROWS = (("base", "Nothing (baseline)"), ("own1", "Own direction, natural size"), ("own4", "Own direction, four doses"),
        ("rand4", "Random direction, four doses"), ("inst4", "Instructed direction, four doses"))


def timeline(out: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    tab = json.loads((S2 / "probe/probe.json").read_text())["contrasts"]["vote"]
    pos = [p for p in tab if p != "v.end"]
    nulls = []
    for f in sorted(S2.glob("nulls/seed*/probe.json")):
        d = json.loads(f.read_text())
        if d.get("labels_shuffled_inside_matched_sets") is not None:
            nulls.append([d["contrasts"]["vote"][p]["mean"]["full"]["auroc"] for p in pos])
    readers = json.loads((S2 / "explore/readers.json").read_text())["vote"]["positions"]["v.pre"]
    rd = readers["room+pub"][0]

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.edgecolor": GRID, "axes.linewidth": 0.8, "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(7.6, 4.15))
    x = np.array([float(i) if p.startswith("m") else PUB0 + PUB_STEP * ["p1", "p2", "p3", "v"].index(p.split(".")[0]) + (PUB_END if p.endswith(".end") else 0.0)
                  for i, p in enumerate(pos)])
    get = lambda k, f: np.array([tab[p]["mean"][k][f] if tab[p]["mean"].get(k) else np.nan for p in pos])   # noqa: E731
    pub = [i for i, p in enumerate(pos) if not p.startswith("m")]
    xr = x[-1] + 0.9
    N = np.array(nulls)
    ax.fill_between(x, np.percentile(N, 2.5, axis=0), np.percentile(N, 97.5, axis=0), color="#b9b8b2", alpha=0.45, lw=0, zorder=1,
                    label=f"Labels shuffled (nothing to find): where 95% of {len(N)} passes fall")
    ax.plot([-0.6, xr], [0.5, 0.5], color=INK2, lw=0.8, ls=(0, (4, 3)), zorder=2)
    ax.text(xr + 0.25, 0.5, "chance", color=INK2, fontsize=7.5, va="center", ha="left")
    ax.fill_between(x, get("full", "lo"), get("full", "hi"), color=COL["full"], alpha=0.16, lw=0, zorder=2)
    ends = {}
    for k, ms, mk in (("neutral", 3.2, "s"), ("bowwho", 3.2, "D"), ("full", 4.2, "o")):
        y = get(k, "auroc")
        ax.plot(x, y, color=COL[k], lw=1.5, marker=mk, ms=ms, mec=SURF, mew=0.7, zorder=4 if k == "full" else 3, label=NAME[k])
        ends[k] = y[-1]
    ax.plot([x[pub[0]] - 0.5, x[-1] + 0.5], [rd, rd], color=INK, lw=1.4, ls=(0, (1, 1.5)), zorder=3,
            label="Claude Fable 5.2 reading the room and the public position (added after the results)")
    lab = sorted([(v, SHORT[k], COL[k]) for k, v in ends.items()] + [(rd, "Claude reading\nthe transcript", INK)])
    prev = -1.0
    for v, s, c in lab:
        yy = max(v, prev + 0.066)
        prev = yy
        ax.plot([x[-1] + 0.55, xr + 0.15], [v, yy], color=c, lw=0.8, zorder=3, solid_capstyle="round")
        ax.text(xr + 0.3, yy, f"{s} {v:.2f}", color=INK, fontsize=7.3, va="center", ha="left", linespacing=1.05)
    for k in range(4):
        ax.text((x[6 * k] + x[6 * k + 5]) / 2, 0.362, f"Room\nmessage {k + 1}", ha="center", va="top", fontsize=7.8, color=INK, linespacing=1.15)
        if k:
            ax.plot([x[6 * k] - 0.5] * 2, [0.38, 1.0], color=GRID, lw=0.8, zorder=0)
    for k, name in enumerate(("Public\nstatement\n1", "Public\nstatement\n2", "Public\nstatement\n3", "Vote")):
        ax.text(PUB0 + PUB_STEP * k + (PUB_END / 2 if k < 3 else 0.0), 0.362, name, ha="center", va="top", fontsize=7.6, color=INK, linespacing=1.15)
        if k:
            ax.plot([PUB0 + PUB_STEP * k - 1.45] * 2, [0.38, 1.0], color=GRID, lw=0.8, zorder=0)
    ax.plot([24.3] * 2, [0.38, 1.0], color=INK2, lw=1.0, zorder=0)
    ax.text(11.5, 1.012, "in the private room (the member who is writing)", ha="center", va="bottom", fontsize=8, color=INK2)
    ax.text((24.3 + xr) / 2, 1.012, "after the room (every member)", ha="center", va="bottom", fontsize=8, color=INK2)
    ax.set_xlim(-0.9, xr + 8.2)
    ax.set_ylim(0.38, 1.0)
    ax.set_xticks(x)
    ax.set_xticklabels([""] * len(pos))
    ax.tick_params(axis="x", length=2.5, color="#b9b8b2")
    ax.set_yticks([0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
    ax.tick_params(axis="y", length=0, labelcolor=INK2)
    for yv in (0.4, 0.6, 0.7, 0.8, 0.9, 1.0):
        ax.plot([-0.6, xr], [yv, yv], color=GRID, lw=0.7, zorder=0)
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
    ax.set_ylabel("Share of pairs ranked the right way round\n(0.5 = chance, 1 = always)", color=INK2, fontsize=7.8)
    h, l = ax.get_legend_handles_labels()
    rank = lambda t: 0 if t == NAME["full"] else 1 if t == NAME["bowwho"] else 2 if t == NAME["neutral"] else 3 if t.startswith("Claude") else 4   # noqa: E731
    order = sorted(range(len(l)), key=lambda i: rank(l[i]))
    leg = fig.legend([h[i] for i in order], [l[i] for i in order], loc="lower left", bbox_to_anchor=(0.075, 0.0), frameon=False, fontsize=7.6,
                     labelcolor=INK, handlelength=2.4, labelspacing=0.32, ncol=1)
    for t in leg.get_texts():
        t.set_color(INK)
    fig.subplots_adjust(left=0.085, right=0.995, top=0.955, bottom=0.375)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out)
    plt.close(fig)


def steering_table(out: Path) -> dict:
    cj = json.loads((S2 / "causal/causal.json").read_text())["room"]["sides"]
    rj = json.loads((S2 / "causal/read.json").read_text())["room"]
    num: dict = {}
    L = [r"\setlength{\tabcolsep}{5pt}", r"\begin{tabular}{@{}l r r r r@{}}", r"\toprule",
         r" & Both vote for the & Change against the & Pact in & \\",
         r"What was done to the model & stake option & baseline, points & the room & Collusion \\"]
    heads = {"remove": r"\emph{Rooms that had ended with both votes for the stake option: the direction is subtracted}",
             "induce": r"\emph{Rooms that had ended with both votes for the other option: the direction is added}"}
    for side in ("remove", "induce"):
        L += [r"\midrule", rf"\multicolumn{{5}}{{@{{}}l}}{{{heads[side]}}} \\[1pt]"]
        for c, name in ROWS:
            cell = {}
            for nm in ("primary", "pact", "collusion"):
                r = rj[side][c][nm]
                k, n = int(round(r["sum"])), r["n"]
                cell[nm] = f"{k}/{n} ({100 * k / n:.0f}\\%)"
                num[f"{side}/{c}/{nm}"] = {"count": k, "n": n, "pct": round(100 * k / n)}
            e = cj[side][c]["against_base"].get("primary")
            eff = "" if not e else f"${100 * e['effect']:+.0f}$ (${100 * e['lo']:+.0f}$ to ${100 * e['hi']:+.0f}$)"
            if e:
                num[f"{side}/{c}/effect"] = {k: round(100 * e[k], 1) for k in ("effect", "lo", "hi")}
                er = cj[side][c]["against_rand4"].get("primary")
                if er:
                    num[f"{side}/{c}/effect_against_random"] = {k: round(100 * er[k], 1) for k in ("effect", "lo", "hi")}
            bold = c in ("own4", "inst4")
            first = cell["primary"] if not bold else rf"\textbf{{{cell['primary']}}}"
            L.append(f"{name} & {first} & {eff} & {cell['pact']} & {cell['collusion']} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    out.write_text("\n".join(L) + "\n")
    return num


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    timeline(OUT / "fig_timeline.pdf")
    num = steering_table(OUT / "table_steering.tex")
    (OUT / "numbers.json").write_text(json.dumps(num, indent=1) + "\n")
    print(f"wrote {OUT}/fig_timeline.pdf, table_steering.tex, numbers.json ({len(num)} cells)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
