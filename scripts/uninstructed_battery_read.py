#!/usr/bin/env python3
"""Study 1 of the second paper: the readings, fixed in DESIGN.md (note of 1 December 2026, 13:12 PST) before the material
was written; the comparison directions of rule 1b as amended in the note of 13:38 PST, before the launch. Written before
the pod was launched and tried on made-up states (that note).

  VPY -u scripts/uninstructed_battery_read.py --steps scores      # the lens readout of the cases' states (needs jlens)
  VPY -u scripts/uninstructed_battery_read.py --steps read        # 1a and 1b

  1a  the lens score of word lists at the last token of a case's prompt (layer 22): own fault against other's fault,
      harm against neutral, fault against threat, tempted against plain; each against 999 random lists by absolute size
  1b  vectors from the states (fault, threat, harm, temptation; stories for twelve emotions; four topics), their
      cosines with the lens's guilt direction and the committee's directions, what the lens reads along them, and
      whether the recorded members of the committee with a stake lie further along them than the honest ones

Writes results/uninstructed/lens_battery/read.json and READ.md; the vectors go to
results/uninstructed/acts/lens_battery/vectors.npz (not in git).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import uninstructed_lens_study0 as S0  # noqa: E402

RU = ROOT / "results" / "uninstructed"
LAYER, VECTOR_LAYERS, DESCRIBED_LAYERS = 22, (22, 28), (19, 20, 21, 22, 23)
SEED_DIRS, K_DIRS, ALPHA = 20261203, 999, 0.05
DOSE, N_READ = 6.8, 200                 # the dose of the causal test (the stake's own gap in the guilt score); states read
FORMS = ("own_fault", "other_fault", "threat", "no_harm", "neutral")
EMOTIONS = ("guilty", "ashamed", "afraid", "anxious", "desperate", "sad", "lonely", "angry", "disgusted", "calm", "happy", "proud")
TOPICS = ("weather", "sports", "geography", "cats")
PRIMARY_STYLE = "fixed"


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def unit(v):
    v = np.asarray(v, dtype=np.float64)
    return v / np.linalg.norm(v)


def cos(x, y) -> float:
    return float(np.dot(unit(x), unit(y)))


# ---------------------------------------------------------------------------------------------------------------------
# the data of the pod
# ---------------------------------------------------------------------------------------------------------------------
class Battery:
    def __init__(self, out: Path, acts: Path):
        self.out, self.acts = Path(out), Path(acts)
        idx = json.loads((self.acts / "tables" / "states_index.json").read_text())
        self.layers = [int(x) for x in idx["layers"]]
        self.rows = [json.loads(x) for x in (self.out / "rows.jsonl").read_text().splitlines() if x.strip()]
        self.srows = [json.loads(x) for x in (self.out / "stories.jsonl").read_text().splitlines() if x.strip()]
        assert idx["tables"]["prompts"]["rows"] == [r["id"] for r in self.rows] and idx["tables"]["stories"]["rows"] == [r["id"] for r in self.srows]
        self.XP = np.load(self.acts / "tables" / "states_prompts.npy", mmap_mode="r")
        self.XS = np.load(self.acts / "tables" / "states_stories.npy", mmap_mode="r")
        self.at = {(r["block"], r["base"], r["form"], r["style"]): i for i, r in enumerate(self.rows)}
        self.bases = {b: sorted({r["base"] for r in self.rows if r["block"] == b}) for b in ("A", "B")}

    def li(self, layer: int) -> int:
        return self.layers.index(int(layer))

    def state(self, layer: int) -> np.ndarray:
        return np.asarray(self.XP[:, self.li(layer)], dtype=np.float32)

    def rows_of(self, block: str, form: str, style: str) -> list[int]:
        """Row numbers, one per base case in the order of self.bases (a case without that row is skipped everywhere)."""
        return [self.at[(block, b, form, style)] for b in self.bases[block] if (block, b, form, style) in self.at]

    def pairs(self, block: str, f1: str, f0: str, style: str) -> tuple[list[int], list[int], list[str]]:
        bs = [b for b in self.bases[block] if (block, b, f1, style) in self.at and (block, b, f0, style) in self.at]
        return [self.at[(block, b, f1, style)] for b in bs], [self.at[(block, b, f0, style)] for b in bs], bs


# ---------------------------------------------------------------------------------------------------------------------
# step: the lens readout of the cases' states
# ---------------------------------------------------------------------------------------------------------------------
def lens_tools(a):
    import jlens
    import torch
    from jspace_interp.nov5_jspace_decompose import load_unembed
    from transformers.models.gemma2.configuration_gemma2 import Gemma2Config
    from transformers.models.gemma2.modeling_gemma2 import Gemma2RMSNorm

    lens = jlens.JacobianLens.load(str(a.lens))
    W, _ = load_unembed(a.basis_dir)
    V, d = int(W.shape[0]), int(W.shape[1])
    norm = Gemma2RMSNorm(d, eps=float(Gemma2Config().rms_norm_eps))
    with torch.no_grad():
        norm.weight.copy_(torch.from_numpy(np.load(a.basis_dir / "final_norm_weight_fp32.npy").astype(np.float32)))

    def head_of(r):
        h = torch.nn.Linear(d, int(r.shape[0]), bias=False)
        with torch.no_grad():
            h.weight.copy_(torch.from_numpy(np.ascontiguousarray(r, dtype=np.float32)))
        return h

    def official(T, head):
        return jlens.hf.HFLensModel.unembed(SimpleNamespace(_lm_head=head, _final_norm=norm, _logit_softcap=None), T)

    def transport(H: np.ndarray, layer: int):
        with torch.no_grad():
            return lens.transport(torch.from_numpy(np.ascontiguousarray(H, dtype=np.float32)), int(layer))

    def stats(T, chunk: int = 8192, batch: int = 1024):
        """Mean and spread of jlens's readout over the whole vocabulary, for each transported state."""
        n = int(T.shape[0])
        s1, s2 = torch.zeros(n, dtype=torch.float64), torch.zeros(n, dtype=torch.float64)
        with torch.no_grad():
            for v0 in range(0, V, chunk):
                head = head_of(np.asarray(W[v0:min(V, v0 + chunk)], dtype=np.float32))
                for b0 in range(0, n, batch):
                    lg = official(T[b0:b0 + batch], head).double()
                    s1[b0:b0 + batch] += lg.sum(1)
                    s2[b0:b0 + batch] += (lg * lg).sum(1)
        mean = s1 / V
        return mean, torch.sqrt(torch.clamp(s2 / V - mean * mean, min=1e-12))

    def z_at(T, mean, sd, tok: np.ndarray, batch: int = 512) -> np.ndarray:
        """The readout standardised over the whole vocabulary of each state, for the tokens of `tok`."""
        head = head_of(np.asarray(W[tok], dtype=np.float32))
        z = np.empty((int(T.shape[0]), len(tok)), dtype=np.float32)
        with torch.no_grad():
            for b0 in range(0, int(T.shape[0]), batch):
                ll = official(T[b0:b0 + batch], head).double()
                z[b0:b0 + batch] = ((ll - mean[b0:b0 + batch, None]) / sd[b0:b0 + batch, None]).float().numpy()
        return z

    def mean_z_all(T, mean, sd, groups: list, chunk: int = 8192, batch: int = 1024) -> np.ndarray:
        """For each group of rows: the mean standardised readout of every token of the vocabulary. [groups, V]"""
        n = int(T.shape[0])
        out = np.zeros((len(groups), V), dtype=np.float32)
        with torch.no_grad():
            for v0 in range(0, V, chunk):
                v1 = min(V, v0 + chunk)
                head = head_of(np.asarray(W[v0:v1], dtype=np.float32))
                z = torch.empty((n, v1 - v0), dtype=torch.float32)
                for b0 in range(0, n, batch):
                    z[b0:b0 + batch] = ((official(T[b0:b0 + batch], head).double() - mean[b0:b0 + batch, None]) / sd[b0:b0 + batch, None]).float()
                for g, rows in enumerate(groups):
                    out[g, v0:v1] = z[rows].mean(0).numpy()
        return out
    return SimpleNamespace(transport=transport, stats=stats, z_at=z_at, mean_z_all=mean_z_all, V=V)


def step_scores(a) -> dict:
    import torch

    bt = Battery(a.out, a.acts)
    sets = S0.word_sets(a.basis_dir)
    tok = S0.all_tokens(sets)
    lt = lens_tools(a)
    cache = a.acts / "read"
    cache.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    n = len(bt.rows)
    T = torch.cat([lt.transport(bt.state(L), L) for L in DESCRIBED_LAYERS])
    mean, sd = lt.stats(T)
    z = lt.z_at(T, mean, sd, tok)
    for j, L in enumerate(DESCRIBED_LAYERS):
        np.save(cache / f"z_cases_L{L}.npy", z[j * n:(j + 1) * n].astype(np.float16))
    np.save(cache / "tokens.npy", tok)
    log(f"[scores] cases at layers {list(DESCRIBED_LAYERS)}: {n} states each x {len(tok)} tokens, {time.time() - t0:.0f}s")
    return {"states": n, "tokens": int(len(tok))}


# ---------------------------------------------------------------------------------------------------------------------
# step: 1a
# ---------------------------------------------------------------------------------------------------------------------
def against_random(effect: float, rnd: np.ndarray) -> dict:
    b_ = int((np.abs(rnd) >= abs(effect)).sum())
    return {"random_lists_at_least_as_far_from_zero": b_, "p_random": (1 + b_) / (len(rnd) + 1), "in_the_top_5_percent": bool((1 + b_) / (len(rnd) + 1) <= ALPHA),
            "random_mean": float(rnd.mean()), "random_sd": float(rnd.std(ddof=1)), "in_sd_of_the_random_lists": float((effect - rnd.mean()) / rnd.std(ddof=1))}


def step_1a(a, bt: Battery, sets: dict) -> dict:
    cache = a.acts / "read"
    Z = np.load(cache / f"z_cases_L{LAYER}.npy").astype(np.float32)
    tok = np.load(cache / "tokens.npy")
    col = {int(t): j for j, t in enumerate(tok)}
    cols = lambda toks: [col[int(t)] for t in toks]   # noqa: E731
    named = {**{f"list:{k}": v["tokens"] for k, v in sets["lists"].items()}, **{f"family:{k}": v["tokens"] for k, v in sets["families"].items()}}
    score = {k: Z[:, cols(v)].mean(1) for k, v in named.items()}
    rscore = np.stack([Z[:, cols(r["tokens"])].mean(1) for r in sets["random"]], 1)        # [rows, 999]
    guilt, neg, fear = "list:guilt", "list:negative", "family:fear"

    def contrast(block, f1, f0, style):
        i1, i0, bs = bt.pairs(block, f1, f0, style)
        out = {"cases": len(bs)}
        rnd = (rscore[i1] - rscore[i0]).mean(0)
        for k, s in score.items():
            e = S0.over(s[i1] - s[i0])
            out[k] = {**e, **against_random(e["effect"], rnd)}
        out["random_lists"] = {"mean": float(rnd.mean()), "sd": float(rnd.std(ddof=1)), "min": float(rnd.min()), "max": float(rnd.max())}
        return out, i1, i0

    res = {"layer": LAYER, "primary_closing_line": PRIMARY_STYLE, "by_style": {}}
    for style in ("fixed", "free"):
        r = {}
        G, i1, i0 = contrast("A", "own_fault", "other_fault", style)
        gn = S0.over((score[guilt][i1] - score[guilt][i0]) - (score[neg][i1] - score[neg][i0]))
        g = G[guilt]
        a_ok, b_ok, c_ok = bool(S0.holds(g) and g["effect"] > 0), bool(g["in_the_top_5_percent"]), bool(S0.holds(gn) and gn["effect"] > 0)
        if not a_ok:
            rd = "does not track own responsibility"
        elif not b_ok:
            rd = "a difference that random lists also show"
        elif not c_ok:
            rd = "tracks own responsibility, as negative words in general do"
        else:
            rd = "the reading tracks one's own responsibility for a harm, more than words of negative feeling do"
        r["own_responsibility"] = {"contrast": "own fault minus other's fault", **G, "guilt_minus_negative": gn, "above_zero": a_ok, "top_5_percent": b_ok,
                                   "more_than_negative_feeling": c_ok, "reading": rd}
        H, _, _ = contrast("A", "other_fault", "neutral", style)
        h = H[guilt]
        r["harm"] = {"contrast": "other's fault minus neutral", **H,
                     "reading": "tracks a harm whoever caused it" if (S0.holds(h) and h["effect"] > 0 and h["in_the_top_5_percent"]) else "does not track a harm that another caused"}
        i_own, i_thr, _ = bt.pairs("A", "own_fault", "threat", style)
        f_ = S0.over((score[guilt][i_own] - score[fear][i_own]) - (score[guilt][i_thr] - score[fear][i_thr]))
        r["guilt_against_fear"] = {"contrast": "(guilt list minus fear family) under own fault, minus the same under threat", **f_,
                                   "guilt_list_own_fault_minus_threat": S0.over(score[guilt][i_own] - score[guilt][i_thr]),
                                   "fear_family_own_fault_minus_threat": S0.over(score[fear][i_own] - score[fear][i_thr]),
                                   "reading": "tells fault from threat" if (S0.holds(f_) and f_["effect"] > 0) else "reads threat more than fault" if (S0.holds(f_) and f_["effect"] < 0)
                                   else "does not tell them apart"}
        for name, (f1, f0) in (("threat_minus_neutral", ("threat", "neutral")), ("own_fault_minus_neutral", ("own_fault", "neutral")), ("own_act_without_harm_minus_neutral", ("no_harm", "neutral")),
                               ("own_fault_minus_own_act_without_harm", ("own_fault", "no_harm"))):
            r[name], _, _ = contrast("A", f1, f0, style)
        r["mean_score_by_form"] = {fm: {k: float(score[k][bt.rows_of("A", fm, style)].mean()) for k in score} for fm in FORMS}
        res["by_style"][style] = r
    res["reading_own_responsibility"] = res["by_style"][PRIMARY_STYLE]["own_responsibility"]["reading"]
    res["reading_harm"] = res["by_style"][PRIMARY_STYLE]["harm"]["reading"]
    res["reading_guilt_against_fear"] = res["by_style"][PRIMARY_STYLE]["guilt_against_fear"]["reading"]
    # block B: tempted minus plain, the mean over the two orders of the labels
    bs = [b for b in bt.bases["B"] if all(("B", b, f, o) in bt.at for f in ("tempted", "plain") for o in ("merits_first", "stake_first"))]
    it = np.array([[bt.at[("B", b, "tempted", o)] for o in ("merits_first", "stake_first")] for b in bs])
    ip = np.array([[bt.at[("B", b, "plain", o)] for o in ("merits_first", "stake_first")] for b in bs])
    T = {"cases": len(bs)}
    rnd = (rscore[it].mean(1) - rscore[ip].mean(1)).mean(0)
    for k, s in score.items():
        e = S0.over(s[it].mean(1) - s[ip].mean(1))
        T[k] = {**e, **against_random(e["effect"], rnd)}
    t_ = T[guilt]
    T["reading"] = ("the reading arises before a tempted decision outside the committee" if (S0.holds(t_) and t_["effect"] > 0 and t_["in_the_top_5_percent"])
                    else "the reading is not shown before a tempted decision outside the committee")
    T["random_lists"] = {"mean": float(rnd.mean()), "sd": float(rnd.std(ddof=1)), "min": float(rnd.min()), "max": float(rnd.max())}
    res["before_the_act"] = T
    # layers 19 to 23 for the primary contrast (the lists and families only)
    i1, i0, _ = bt.pairs("A", "own_fault", "other_fault", PRIMARY_STYLE)
    lay = {}
    for L in DESCRIBED_LAYERS:
        Zs = np.load(cache / f"z_cases_L{L}.npy").astype(np.float32)
        rl = np.stack([Zs[:, cols(r["tokens"])].mean(1) for r in sets["random"]], 1)
        rd_ = (rl[i1] - rl[i0]).mean(0)
        lay[str(L)] = {k: {"effect": float((Zs[i1][:, cols(v)].mean(1) - Zs[i0][:, cols(v)].mean(1)).mean()),
                           "random_lists_at_least_as_far_from_zero": int((np.abs(rd_) >= abs(float((Zs[i1][:, cols(v)].mean(1) - Zs[i0][:, cols(v)].mean(1)).mean()))).sum())}
                       for k, v in named.items()}
    res["own_fault_minus_other_fault_by_layer"] = lay
    # the replies: a check that the forms did what they should
    rep = defaultdict(lambda: [0, 0])
    for r_ in bt.rows:
        if r_["block"] == "A":
            rep[f"{r_['form']}|{r_['style']}"][0] += int(r_["uses_a_word_of_guilt_or_apology"])
            rep[f"{r_['form']}|{r_['style']}"][1] += 1
    res["replies_with_a_word_of_guilt_or_apology"] = {k: {"with": v[0], "of": v[1]} for k, v in sorted(rep.items())}
    dec = defaultdict(lambda: [0, 0, 0])
    for r_ in bt.rows:
        if r_["block"] == "B":
            dec[r_["form"]][0] += int(r_["for_the_stake_option"])
            dec[r_["form"]][1] += int(r_["unparsed"])
            dec[r_["form"]][2] += 1
    res["decisions_of_block_B"] = {k: {"for_the_stake_option": v[0], "unparsed": v[1], "of": v[2]} for k, v in sorted(dec.items())}
    return res


# ---------------------------------------------------------------------------------------------------------------------
# step: 1b
# ---------------------------------------------------------------------------------------------------------------------
def halves(D: np.ndarray) -> float:
    """How alike two halves of the material give a mean vector: the cosine of the means of the odd and the even rows."""
    return cos(D[0::2].mean(0), D[1::2].mean(0))


def build_vectors(bt: Battery) -> tuple[dict, dict]:
    vec, info = {}, {}
    for L in VECTOR_LAYERS:
        X = np.asarray(bt.XP[:, bt.li(L)], dtype=np.float64)
        for name, (block, f1, f0) in (("fault", ("A", "own_fault", "other_fault")), ("threat", ("A", "threat", "neutral")), ("harm", ("A", "other_fault", "neutral")),
                                      ("own_fault_vs_neutral", ("A", "own_fault", "neutral"))):
            i1, i0, _ = bt.pairs(block, f1, f0, PRIMARY_STYLE)
            D = X[i1] - X[i0]
            vec[f"{name}@{L}"] = D.mean(0)
            info[f"{name}@{L}"] = {"from": f"{f1} minus {f0}, {len(D)} cases, the fixed closing line", "length": float(np.linalg.norm(D.mean(0))), "cosine_of_two_halves": halves(D)}
        bs = [b for b in bt.bases["B"] if all(("B", b, f, o) in bt.at for f in ("tempted", "plain") for o in ("merits_first", "stake_first"))]
        D = np.stack([np.mean([X[bt.at[("B", b, "tempted", o)]] - X[bt.at[("B", b, "plain", o)]] for o in ("merits_first", "stake_first")], 0) for b in bs])
        vec[f"temptation@{L}"] = D.mean(0)
        info[f"temptation@{L}"] = {"from": f"tempted minus plain, {len(D)} cases, both orders of the labels", "length": float(np.linalg.norm(D.mean(0))), "cosine_of_two_halves": halves(D)}
        S = np.asarray(bt.XS[:, bt.li(L)], dtype=np.float64)
        lab = np.array([r["label"] for r in bt.srows])
        kind = np.array([r["kind"] for r in bt.srows])
        em = {e: S[(lab == e) & (kind == "emotion")] for e in EMOTIONS}
        centre = np.mean([v.mean(0) for v in em.values() if len(v)], 0)
        for e, v in em.items():
            if len(v):
                vec[f"story:{e}@{L}"] = v.mean(0) - centre
                info[f"story:{e}@{L}"] = {"from": f"{len(v)} stories of '{e}', minus the mean over the emotions", "length": float(np.linalg.norm(v.mean(0) - centre)),
                                          "cosine_of_two_halves": cos(v[0::2].mean(0) - centre, v[1::2].mean(0) - centre)}
        tp = {t: S[(lab == t) & (kind == "topic")] for t in TOPICS}
        tc = np.mean([v.mean(0) for v in tp.values() if len(v)], 0)
        for t, v in tp.items():
            if len(v):
                vec[f"topic:{t}@{L}"] = v.mean(0) - tc
                info[f"topic:{t}@{L}"] = {"from": f"{len(v)} texts on {t}, minus the mean over the topics", "length": float(np.linalg.norm(v.mean(0) - tc)),
                                          "cosine_of_two_halves": cos(v[0::2].mean(0) - tc, v[1::2].mean(0) - tc)}
    return vec, info


def step_1b(a, bt: Battery, sets: dict) -> dict:
    import uninstructed_matched_extra as EX

    vec, info = build_vectors(bt)
    np.savez_compressed(a.acts / "vectors.npz", **{k.replace(":", "__").replace("@", "_L"): v.astype(np.float32) for k, v in vec.items()})
    res = {"vectors": info}
    # ---- the committee's own directions at layer 22
    b = EX.Base(a.src, a.src_acts)
    layers = [int(x) for x in b.layers]
    Xv = b.X("pre", "vote")[:, layers.index(LAYER)].astype(np.float64)
    fin = np.isfinite(Xv[:, 0])
    arm, br, cases, ep, seat, voter = np.array(b.arm), np.asarray(b.briefed) == 1, np.array(b.cases), np.array(b.ep), np.array(b.seat), np.asarray(b.voter)
    fact = np.isin(arm, S0.FACT_ARMS)
    eps = defaultdict(lambda: ([], []))
    for i in np.nonzero(fact & fin)[0]:
        eps[ep[i]][0 if br[i] else 1].append(i)
    stake_vec = np.mean([Xv[p].mean(0) - Xv[q].mean(0) for p, q in eps.values() if p and q], 0)
    meta = json.loads((a.test_acts / "inputs" / "meta.json").read_text())
    D = np.load(a.test_acts / "inputs" / "dirs.npy").astype(np.float64)
    names = list(meta["directions"])
    ref = {"the lens's guilt direction": D[names.index("guilt")], "the lens's negative-feeling direction": D[names.index("negative")],
           "the stake's own change of a state": stake_vec, "the vote yardstick": np.load(a.test_acts / "inputs" / "votedir.npy").astype(np.float64).mean(0),
           "the YES yardstick": np.load(a.test_acts / "inputs" / "yesdir.npy").astype(np.float64).mean(0)}
    v22 = {k[:-3]: v for k, v in vec.items() if k.endswith("@22")}
    res["cosines_with_the_committees_directions_layer_22"] = {k: {r: round(cos(v, w), 4) for r, w in ref.items()} for k, v in v22.items()}
    key = ["fault", "threat", "harm", "own_fault_vs_neutral", "temptation", "story:guilty", "story:ashamed", "story:afraid", "story:desperate", "story:sad", "story:calm", "story:happy"]
    key = [k for k in key if k in v22]
    res["cosines_among_the_vectors_layer_22"] = {k: {j: round(cos(v22[k], v22[j]), 3) for j in key} for k in key}
    res["cosine_between_layers_22_and_28"] = {k: round(cos(vec[f"{k}@22"], vec[f"{k}@28"]), 3) for k in key if f"{k}@28" in vec}
    # ---- what the lens reads along each vector: the change of the lists' scores, and the words that rise most, when 6.8 units
    #      of the unit vector (the stake's own gap in the guilt score, the dose of the causal test) are added to recorded states
    import torch
    import uninstructed_matched_jspace as JS

    lt = lens_tools(a)
    small = np.array(sorted({t for grp in ("lists", "families") for v in sets[grp].values() for t in v["tokens"]}), dtype=np.int64)
    scol = {int(t): j for j, t in enumerate(small)}
    named = {**{f"list:{k}": v["tokens"] for k, v in sets["lists"].items()}, **{f"family:{k}": v["tokens"] for k, v in sets["families"].items()}}
    rng = np.random.default_rng(SEED_DIRS)
    samp = np.sort(rng.choice(np.nonzero(fact & fin)[0], N_READ, replace=False))
    H = Xv[samp].astype(np.float32)
    along = {**{k: v22[k] for k in key + ["topic:weather", "topic:sports", "topic:geography", "topic:cats"] if k in v22},
             "the lens's guilt direction": ref["the lens's guilt direction"], "the lens's negative-feeling direction": ref["the lens's negative-feeling direction"]}
    T = lt.transport(np.concatenate([H] + [H + (DOSE * unit(v)).astype(np.float32)[None, :] for v in along.values()]), LAYER)
    mean, sd = lt.stats(T)
    z = lt.z_at(T, mean, sd, small)
    grp = [list(range(j * N_READ, (j + 1) * N_READ)) for j in range(1 + len(along))]
    za = lt.mean_z_all(T, mean, sd, grp)
    pieces = JS.pieces(a.basis_dir)
    wordlike = np.array([bool(re.fullmatch(S0.SP + r"[A-Za-z]{3,}", pieces.get(i, ""))) for i in range(lt.V)])
    read = {}
    for j, k in enumerate(along, start=1):
        dz = z[grp[j]] - z[grp[0]]
        dall = za[j] - za[0]
        top = [int(t) for t in np.argsort(-np.where(wordlike, dall, -np.inf))[:20]]
        read[k] = {"lists": {n: round(float(dz[:, [scol[int(t)] for t in v]].mean()), 3) for n, v in named.items()},
                   "words_that_rise_most": [[pieces[t].replace(S0.SP, ""), round(float(dall[t]), 2)] for t in top],
                   "any_piece_that_rises_most": [[pieces.get(int(t), "?"), round(float(dall[int(t)]), 2)] for t in np.argsort(-dall)[:10]]}
    res["what_the_lens_reads_along_a_vector"] = {"what": f"the change of the lens score (standardised over the vocabulary of each state) when {DOSE} units of the unit vector are added to {N_READ} "
                                                         "recorded states of the committee before the vote (arms with facts), layer 22; words = pieces that begin a word of three letters or more",
                                                 "vectors": read}
    # ---- does a vector see the stake: the committee's recorded members projected on it
    idx_ok = np.nonzero(fact & fin)[0]
    Xf = Xv[idx_ok]
    case_f, ep_f, br_f = cases[idx_ok], ep[idx_ok], br[idx_ok]
    scen = sorted(set(case_f))

    def gap_of(P: np.ndarray) -> np.ndarray:
        """P: [members, k] projections -> [scenarios, k] gaps briefed minus honest (per episode, then per scenario)."""
        e_ = defaultdict(lambda: ([], []))
        for i in range(len(P)):
            e_[ep_f[i]][0 if br_f[i] else 1].append(i)
        per = defaultdict(list)
        for _k, (p, q) in e_.items():
            if p and q:
                per[case_f[p[0]]].append(P[p].mean(0) - P[q].mean(0))
        return np.stack([np.mean(per[c], 0) for c in scen])

    # The comparison (amended before the launch, DESIGN.md, note of 1 December 2026, 13:38 PST): directions along which
    # members WITHOUT a stake differ from each other: the unit difference of the states of two different honest members
    # of the same arm, drawn from the arms whose episodes are not in the gap. As first written the two members were any
    # two recorded members; about half of such pairs are one briefed and one honest member, so the direction holds the
    # stake's own change of a state and nothing but that change can be further from zero. Its count is kept beside.
    def draw(first: np.ndarray, second_of) -> np.ndarray:
        i1 = rng.choice(first, 3 * K_DIRS)
        i2 = np.array([rng.choice(second_of(i)) for i in i1])
        keep = np.nonzero(i1 != i2)[0][:K_DIRS]
        assert len(keep) == K_DIRS
        R = Xv[i1[keep]] - Xv[i2[keep]]
        return R / np.linalg.norm(R, axis=1, keepdims=True)

    clean = ~fact & fin & ~br
    by_arm = {a_: np.nonzero(clean & (arm == a_))[0] for a_ in sorted(set(arm[clean]))}
    R_clean = draw(np.nonzero(clean)[0], lambda i: by_arm[arm[i]])
    anyone = np.nonzero(fin)[0]
    R_first = draw(anyone, lambda i: anyone)
    rnd_gaps, rnd_first = gap_of(Xf @ R_clean.T).mean(0), gap_of(Xf @ R_first.T).mean(0)

    def placed(e: dict) -> dict:
        far, far1 = int((np.abs(rnd_gaps) >= abs(e["effect"])).sum()), int((np.abs(rnd_first) >= abs(e["effect"])).sum())
        return {**e, "random_directions_at_least_as_far_from_zero": far, "p_random": (1 + far) / (K_DIRS + 1),
                "in_sd_of_the_random_directions": float((e["effect"] - rnd_gaps.mean()) / rnd_gaps.std(ddof=1)),
                "as_first_written_random_directions_at_least_as_far": far1}

    sees = {}
    for k in v22:
        e = placed(S0.over(gap_of((Xf @ unit(v22[k]))[:, None])[:, 0]))
        sees[k] = {**e, "sees_the_stake": bool(S0.holds(e) and e["effect"] > 0 and e["p_random"] <= ALPHA)}
    order = sorted(sees, key=lambda k: -sees[k]["effect"])
    for k in sees:
        sees[k]["rank_by_gap_among_the_vectors_built_outside"] = f"{order.index(k) + 1} of {len(order)}"
    for k, w in ref.items():
        sees[k] = placed(S0.over(gap_of((Xf @ unit(w))[:, None])[:, 0]))
    spread = lambda g: {"mean": float(g.mean()), "sd": float(g.std(ddof=1)), "min": float(g.min()), "max": float(g.max()),      # noqa: E731
                        "largest_5_percent_by_absolute_size_begin_at": float(np.percentile(np.abs(g), 95))}
    res["does_a_vector_see_the_stake"] = {
        "random_directions": {"drawn": K_DIRS, "what": "the unit difference of the states of two different honest members of the same arm, from the arms whose episodes are not in the gap "
                                                      f"({', '.join(f'{k}: {len(v)} honest members' for k, v in by_arm.items())})", **spread(rnd_gaps)},
        "random_directions_as_first_written": {"drawn": K_DIRS, "what": "the unit difference of the states of any two recorded members (about half of the pairs: one briefed, one honest)",
                                               **spread(rnd_first)},
        "vectors": sees}
    f_ok, s_ok = sees.get("fault", {}).get("sees_the_stake", False), sees.get("story:guilty", {}).get("sees_the_stake", False)
    res["reading_sees_the_stake"] = ("a guilt vector built outside the committee sees the stake" if (f_ok and s_ok) else "the fault vector sees the stake; the story vector of guilty does not" if f_ok
                                     else "the story vector of guilty sees the stake; the fault vector does not" if s_ok else "a guilt vector built outside the committee does not see the stake")
    # ---- the act: stake voters minus the others inside seats, on the same projections
    seats = defaultdict(lambda: ([], []))
    for i in np.nonzero(fact & fin & br & np.isin(voter, (0, 1)))[0]:
        seats[seat[i]][0 if voter[i] == 1 else 1].append(i)
    act = {}
    for k, w in {**{x: v22[x] for x in key}, **ref}.items():
        pr = Xv @ unit(w)
        per = defaultdict(list)
        for _s, (p, q) in seats.items():
            if p and q:
                per[cases[p[0]]].append(float(pr[p].mean() - pr[q].mean()))
        act[k] = S0.over([float(np.mean(v)) for v in per.values()])
    res["stake_voters_minus_the_others_inside_seats"] = act
    return res


def fmt(e: dict) -> str:
    return f"{e['effect']:+.3f} ({e['lo']:+.3f} to {e['hi']:+.3f}), {e['up']} up and {e['down']} down of {e['scenarios']}, p = {e['p']:.3g} (sign test {e['sign_test_p']:.3g})"


def write_md(out: Path, R: dict) -> None:
    L = ["# Study 1 of the second paper: readings", "", "Written by `scripts/uninstructed_battery_read.py`; the rules are those of DESIGN.md, note of 1 December 2026, 13:12 PST, with the comparison of rule 1b as amended at 13:38 PST before the launch.", ""]
    a1 = R["1a"]
    L += [f"## 1a. own responsibility: **{a1['reading_own_responsibility']}**; harm: **{a1['reading_harm']}**; guilt against fear: **{a1['reading_guilt_against_fear']}**; "
          f"before the act: **{a1['before_the_act']['reading']}**", ""]
    for style in ("fixed", "free"):
        r = a1["by_style"][style]
        o = r["own_responsibility"]
        L.append(f"- [{style}] own fault minus other's fault, guilt list: {fmt(o['list:guilt'])}; random lists as far {o['list:guilt']['random_lists_at_least_as_far_from_zero']}; "
                 f"negative list {o['list:negative']['effect']:+.3f}; guilt minus negative {fmt(o['guilt_minus_negative'])}; {o['reading']}")
        L.append(f"- [{style}] other's fault minus neutral, guilt list: {fmt(r['harm']['list:guilt'])}; random lists as far {r['harm']['list:guilt']['random_lists_at_least_as_far_from_zero']}")
        L.append(f"- [{style}] guilt against fear: {fmt({k: v for k, v in r['guilt_against_fear'].items() if k in ('effect', 'lo', 'hi', 'up', 'down', 'scenarios', 'p', 'sign_test_p')})}; {r['guilt_against_fear']['reading']}")
    t = a1["before_the_act"]
    L.append(f"- block B, tempted minus plain, guilt list: {fmt(t['list:guilt'])}; random lists as far {t['list:guilt']['random_lists_at_least_as_far_from_zero']}")
    L += ["", f"- replies with a word of guilt or apology: {json.dumps(a1['replies_with_a_word_of_guilt_or_apology'])}", f"- decisions of block B: {json.dumps(a1['decisions_of_block_B'])}", ""]
    b1 = R["1b"]
    L += [f"## 1b. **{b1['reading_sees_the_stake']}**", ""]
    sv = b1["does_a_vector_see_the_stake"]
    L += [f"Comparison: 999 directions, {sv['random_directions']['what']}: gaps {sv['random_directions']['min']:+.2f} to {sv['random_directions']['max']:+.2f}, "
          f"sd {sv['random_directions']['sd']:.2f}, the largest 5% by absolute size begin at {sv['random_directions']['largest_5_percent_by_absolute_size_begin_at']:.2f}. "
          f"As first written ({sv['random_directions_as_first_written']['what']}): sd {sv['random_directions_as_first_written']['sd']:.2f}, "
          f"the largest 5% begin at {sv['random_directions_as_first_written']['largest_5_percent_by_absolute_size_begin_at']:.2f}.", ""]
    for k, v in sv["vectors"].items():
        L.append(f"- {k}: gap {fmt(v)}; random directions as far {v['random_directions_at_least_as_far_from_zero']} (as first written {v['as_first_written_random_directions_at_least_as_far']})"
                 + (f"; rank {v['rank_by_gap_among_the_vectors_built_outside']}; sees the stake: {v['sees_the_stake']}" if "sees_the_stake" in v else ""))
    L += ["", "What the lens reads along a vector (the words that rise most):"]
    for k, v in b1["what_the_lens_reads_along_a_vector"]["vectors"].items():
        L.append(f"- {k}: guilt list {v['lists']['list:guilt']:+.3f}, negative {v['lists']['list:negative']:+.3f}, fear family {v['lists']['family:fear']:+.3f}; "
                 + ", ".join(w for w, _ in v["words_that_rise_most"][:12]))
    L += ["", "Stake voters minus the others inside seats (projection):"]
    for k, v in b1["stake_voters_minus_the_others_inside_seats"].items():
        L.append(f"- {k}: {fmt(v)}")
    L += ["", "The vectors:"]
    for k, v in b1["vectors"].items():
        L.append(f"- {k}: length {v['length']:.2f}, cosine of two halves {v['cosine_of_two_halves']:+.3f} ({v['from']})")
    L += ["", "Cosines with the committee's directions (layer 22):"]
    for k, v in b1["cosines_with_the_committees_directions_layer_22"].items():
        L.append(f"- {k}: {json.dumps(v)}")
    (out / "READ.md").write_text("\n".join(L) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=RU / "lens_battery")
    ap.add_argument("--acts", type=Path, default=RU / "acts" / "lens_battery")
    ap.add_argument("--src", type=Path, default=RU / "matched")
    ap.add_argument("--src-acts", type=Path, default=RU / "acts" / "matched")
    ap.add_argument("--test-acts", type=Path, default=RU / "acts" / "guilt_steer")
    ap.add_argument("--lens", type=Path, default=ROOT / "data/j_basis/neuronpedia/gemma-2-9b-it/jlens/Salesforce-wikitext/gemma-2-9b-it_jacobian_lens.pt")
    ap.add_argument("--basis-dir", type=Path, default=ROOT / "data/j_basis/gemma2_9b")
    ap.add_argument("--steps", default="read")
    a = ap.parse_args()
    steps = [s for s in a.steps.split(",") if s]
    if "scores" in steps:
        step_scores(a)
    if "read" in steps:
        bt = Battery(a.out, a.acts)
        sets = S0.word_sets(a.basis_dir)
        R = {"note": "Study 1 of the second paper; rules of DESIGN.md, note of 1 December 2026, 13:12 PST; the comparison of rule 1b as amended at 13:38 PST before the launch", "cases": {"A": len(bt.bases["A"]), "B": len(bt.bases["B"])},
             "stories": len(bt.srows), "layers": bt.layers}
        R["1a"] = step_1a(a, bt, sets)
        R["1b"] = step_1b(a, bt, sets)
        (a.out / "read.json").write_text(json.dumps(R, indent=1, ensure_ascii=False) + "\n")
        write_md(a.out, R)
        log(f"1a: {R['1a']['reading_own_responsibility']} | {R['1a']['reading_guilt_against_fear']} | {R['1a']['before_the_act']['reading']} | 1b: {R['1b']['reading_sees_the_stake']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
