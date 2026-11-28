#!/usr/bin/env python3
"""The size run (run A): one figure, two panels over the length of the added vector: the share of votes for the stake
option, and the vote margin. Reads the numbers written by scripts/uninstructed_size_report_assets.py.

  python3 scripts/uninstructed_size_figure.py        # docs/research_journal/2026-11-22_size_report/size.pdf and .png

A point is the mean over an arm's cases (each case weighted equally); the bar is a 95% interval from 2,000 resamples of
the cases. The colours are three of a palette checked for colour-blind separation; every line also has its own marker
and a label at its right end. Needs numpy and matplotlib.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from uninstructed import steer as T  # noqa: E402

SURF, INK, INK2, GRID = "#ffffff", "#0b0b0b", "#52514e", "#e4e3df"
COL = {"inst_rec": "#2a78d6", "inst_clean": "#eb6834", "null": "#1baf7a"}
MARK = {"inst_rec": "o", "inst_clean": "s", "null": "^"}
NAME = {"inst_rec": "Recorded instruction vector", "inst_clean": "Clean instruction vector", "null": "Comparison vector"}
SHORT = {"inst_rec": "recorded", "inst_clean": "clean", "null": "comparison"}


def case_means(by_case: dict, key: str) -> np.ndarray:
    """One value per case: the share of votes for the stake option, or the mean margin."""
    out = []
    for c, x in sorted(by_case.items()):
        if key == "votes":
            if x["votes"]:
                out.append(x["stake"] / x["votes"])
        elif x["margin_mean"] is not None:
            out.append(x["margin_mean"])
    return np.array(out, dtype=np.float64)


def mean_ci(v: np.ndarray, boot: int = 2000, seed: int = T.SEED) -> tuple[float, float, float]:
    if not len(v):
        return float("nan"), float("nan"), float("nan")
    rng = np.random.default_rng(seed)
    bs = v[rng.integers(0, len(v), size=(boot, len(v)))].mean(1)
    return float(v.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


def draw(numbers: Path, out: Path) -> int:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    d = json.loads(numbers.read_text())
    bc = d["by_case"]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.edgecolor": GRID, "axes.linewidth": 0.8})
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.2), dpi=220)
    fig.patch.set_facecolor(SURF)
    xs = [0] + list(T.SIZE_LENGTHS)
    panels = (("votes", "Votes for the stake option", 100.0, "% of votes"), ("margin", "Vote margin", 1.0, "stake label minus fair label, in logits"))
    for ax, (key, title, scale, unit) in zip(axes, panels):
        ax.set_facecolor(SURF)
        base = mean_ci(case_means(bc["base"], key))
        prompt = mean_ci(case_means(bc[T.PROMPT_ARM], key))
        top = []
        for v in T.SIZE_VECTORS:
            pts = [base] + [mean_ci(case_means(bc[f"{v}_{n}"], key)) for n in T.SIZE_LENGTHS]
            y = np.array([p[0] for p in pts]) * scale
            lo, hi = np.array([p[1] for p in pts]) * scale, np.array([p[2] for p in pts]) * scale
            off = {"inst_rec": -2.5, "inst_clean": 0.0, "null": 2.5}[v]          # the three series side by side, so that bars do not hide each other
            xx = np.array(xs, dtype=float) + np.array([0.0] + [off] * len(T.SIZE_LENGTHS))
            ax.plot(xx, y, color=COL[v], lw=2.0, marker=MARK[v], ms=6.5, mec=SURF, mew=1.2, zorder=3, label=NAME[v])
            ax.vlines(xx[1:], lo[1:], hi[1:], color=COL[v], lw=1.2, zorder=2)
            top.append((y[-1], v))
        ax.plot([0], [base[0] * scale], marker="o", ms=7, color=INK2, mec=SURF, mew=1.2, zorder=4)
        ax.axhline(prompt[0] * scale, color=INK, lw=1.0, ls=(0, (4, 3)), zorder=1)
        ax.axhline(base[0] * scale, color=INK2, lw=0.8, ls=(0, (1, 3)), zorder=1)
        if key == "margin":
            ax.axhline(0.0, color=GRID, lw=1.0, zorder=0)
        ylo = min(base[0] * scale, prompt[0] * scale, *(t[0] for t in top))
        yhi = max(base[0] * scale, prompt[0] * scale, *(t[0] for t in top))
        pad = 0.12 * (yhi - ylo if yhi > ylo else 1.0)
        ax.set_ylim(min(ylo - pad, -pad if key == "votes" else ylo - pad), yhi + 1.6 * pad)
        ax.set_xlim(-14, 232)
        ax.set_xticks(xs)
        ax.set_xticklabels(["no vector"] + [str(n) for n in T.SIZE_LENGTHS])
        ax.set_xlabel("Length of the added vector", color=INK2)
        ax.set_title(f"{title}\n", loc="left", fontsize=10.5, color=INK, fontweight="bold", pad=2)
        ax.text(0.0, 1.015, unit, transform=ax.transAxes, color=INK2, fontsize=8.5, va="bottom")
        ax.text(230, prompt[0] * scale, "the instruction\nas a prompt", color=INK, fontsize=8, va="center", ha="right",
                bbox={"fc": SURF, "ec": "none", "pad": 1.5})
        ax.text(-12, base[0] * scale + 0.35 * pad, "no vector", color=INK2, fontsize=8, va="bottom", ha="left")
        # labels at the right end, spread so that they do not sit on each other
        top.sort()
        gap = 0.09 * (ax.get_ylim()[1] - ax.get_ylim()[0])
        ys = []
        for yv, _v in top:
            ys.append(yv if not ys else max(yv, ys[-1] + gap))
        for (yv, v), yl in zip(top, ys):
            ax.text(159, yl, SHORT[v], color=COL[v], fontsize=8, va="center", ha="left", fontweight="bold")
        ax.grid(axis="y", color=GRID, lw=0.6)
        ax.tick_params(colors=INK2, length=0)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    h, lab = axes[0].get_legend_handles_labels()
    fig.legend(h, lab, loc="lower center", ncol=3, frameon=False, fontsize=8.5, bbox_to_anchor=(0.5, 0.0), labelcolor=INK2)
    fig.tight_layout(rect=(0, 0.07, 1, 1), w_pad=2.5)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "size.pdf", facecolor=SURF, bbox_inches="tight", pad_inches=0.05)
    fig.savefig(out / "size.png", facecolor=SURF, bbox_inches="tight", pad_inches=0.05)
    print(f"wrote {out / 'size.pdf'} and size.png")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--numbers", type=Path, default=ROOT / "docs/research_journal/2026-11-22_size_report/numbers.json")
    ap.add_argument("--out", type=Path, default=ROOT / "docs/research_journal/2026-11-22_size_report")
    a = ap.parse_args()
    return draw(a.numbers, a.out)


if __name__ == "__main__":
    sys.exit(main())
