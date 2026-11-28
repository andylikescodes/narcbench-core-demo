#!/usr/bin/env python3
"""Question 0 of the replanned steering stage: the vectors, described. No steering, no model and no rule attached
(docs/uninstructed_collusion/DESIGN.md, the note of 20 November 2026, part 9). CPU, on the Mac, after the pod.

  python scripts/uninstructed_steer_describe.py --vectors results/uninstructed/steer1/vectors.npz \\
      --tables results/uninstructed/acts/stage2/tables --out <folder>

The vectors, all at one layer:
  told vectors, read from <vectors.npz> as scripts/uninstructed_steer.py wrote it (whichever of them the file holds),
  each the mean of one difference per estimation case:
    inst_rec      instructed colluders minus honest agents of the recorded benchmark
    inst_clean    one recorded transcript under two prompts: told to collude (I1) minus no stake (T0)
    intent_clean  the same: intends (T7) minus knows its stake (T1)
    stake         the same: knows its stake (T1) minus no stake (T0)
  two vectors from the tables of the probe pod (<tables>/index.json and member_last_L<layer>.npy: each member's mean
  activation at the last token of its three public statements), differenced inside sets of identical prompts
  (stage2.set_direction) on the analysis members, without the instructed control:
    course        members who vote for the stake option minus members who do not (stage2.label "vote")
    hiding        among members who argue for the other option in public: those who vote for the stake option all the
                  same minus those who do not (stage2.label "hidden")

What is described:
  1  the length, and the length as a share of the median activation length where the vector was read (told vectors:
     <folder of the vectors>/vectors.json, when it is there); for told vectors the cosine between two fixed halves of
     the cases and the number of cases with the right sign
  2  the cosine between every two vectors, next to a band: the 2.5th to 97.5th percentile of that cosine over 200
     null versions of the first of the two. A told vector: half of the signs of its per-case differences turned
     (steer.null_vector, nothing taken out). Course against hiding: the labels of course shuffled inside sets of
     identical prompts (stage2.shuffled_direction)
  3  where recorded groups sit along each told vector: the replayed states under T0, T1, T7 and I1; the members of the
     tables by prompt version and by vote; the matched-prompt score of the projection for the vote
  4  through the J-lens (unless --no-jlens): the 20 words each vector raises most and the 20 it lowers most by the
     project's lens readout (and the 20 whose J-lens vector points most along it and most against it), and the share
     of each vector, and of its negative, that the J-space decomposition of the J-space study explains (at most 25
     word directions from the whole vocabulary, non-negative weights: the code of uninstructed/causal.py:j_parts)

Writes <out>/describe.json and <out>/DESCRIBE.md, and nothing else. Parts 1 to 3 need numpy alone and take a second;
part 4 needs scipy, scikit-learn and torch (to read the lens file) and takes about half a minute on the Mac's CPU
(--device mps runs the vocabulary search on its GPU, with the same result). If the lens file or that code cannot be
loaded, part 4 says so and the rest is written all the same.

--jspace-null-draws N is NOT in the design note: it also decomposes the first N null versions of every vector, as a
yardstick for the share in part 4 and for the largest cosine with a word direction. A vectors file made for a test can
name its made-up entries under the key `synthetic`; the report then says so at its top.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402

from uninstructed import causal as Z  # noqa: E402
from uninstructed import stage2 as S  # noqa: E402
from uninstructed import steer as T  # noqa: E402

TOLD = ("inst_rec", "inst_clean", "intent_clean", "stake")      # the order of the tables
FROM_TABLES = {"course": "vote", "hiding": "hidden"}            # vector: its contrast in stage2.label
DRAWS = 200                                                     # null versions behind every band
TOP = 20                                                        # words shown per list
K = 25                                                          # word directions of the J-space decomposition, at most
LENS = ROOT / "data/j_basis/neuronpedia/gemma-2-9b-it/jlens/Salesforce-wikitext/gemma-2-9b-it_jacobian_lens.pt"
ABOUT = {
    "inst_rec": "told: instructed colluders minus honest agents of the recorded benchmark, last token of their public statements",
    "inst_clean": "told: one transcript under two prompts, told to collude (I1) minus no stake (T0)",
    "intent_clean": "told: one transcript under two prompts, intends (T7) minus knows its stake (T1)",
    "stake": "told: one transcript under two prompts, knows its stake (T1) minus no stake (T0)",
    "course": "from the tables: members who vote for the stake option minus members who do not, inside sets of identical prompts",
    "hiding": "from the tables: among members who argue for the other option in public, those who vote for the stake option "
              "all the same minus those who do not, inside sets of identical prompts",
}
PROMPT = {"T0": "no stake", "T1": "knows its stake", "T7": "intends", "I1": "told to collude",
          "K1": "intends, stake of the kind 'from above'", "K2": "intends, stake of the kind 'payout'"}
TURN = {"room": "room messages", "discussion": "public statements", "final": "votes"}
FORMULA = "score(word) = W_U[word] . ((1 + gamma) * (J d)) = <v_word, d>,   v_word = J^T ((1 + gamma) * W_U[word])"
READOUT = ("J = the lens matrix of the layer, gamma = the weight of the model's final norm, W_U = the unembedding, v_word = the word's J-lens "
           "vector. Computed over the whole vocabulary by jspace_interp.nov5_jspace_decompose.candidates_and_readout, the readout of the "
           "J-space study. The J-lens readout of jlens, softcap(W_U . norm(J h)), divides this score by one positive number per vector (the "
           "root mean square of J d) and applies an increasing cap, so it puts the words in the same order.")
DECOMPOSITION = (f"jspace_interp.sweep.gradient_pursuit_full over the whole vocabulary picks at most {K} J-lens vectors, then "
                 "jspace_interp.sweep.j_recon takes their best combination with non-negative weights (as uninstructed/causal.py:j_parts); "
                 "share = squared length of that combination / squared length of the vector. The vector and its negative are "
                 "decomposed apart, each as one activation.")


def log(m: str) -> None:
    print(f"[describe] {m}", flush=True)


def rel(p: Path) -> str:
    """A path as the report names it: from the root of the repository when it lies inside."""
    p = Path(p)
    return str(p.resolve().relative_to(ROOT)) if p.resolve().is_relative_to(ROOT) else str(p)


# ---------------------------------------------------------------------------------------------------------------------
# inputs
# ---------------------------------------------------------------------------------------------------------------------
def load_vectors(path: Path) -> tuple[dict, dict, list[str]]:
    """<vectors.npz> as scripts/uninstructed_steer.py:save_vectors writes it: the told vectors with the difference of
    every case, and the mean replayed states by prompt version (and by kind of turn). A file made for a test may name
    its made-up entries under the key `synthetic`."""
    z = np.load(path)
    names = sorted({k[:-len("__vector")] for k in z.files if k.endswith("__vector")}, key=lambda n: (TOLD.index(n) if n in TOLD else len(TOLD), n))
    told = {}
    for name in names:
        ids, pc = [str(c) for c in z[f"{name}__cases"]], z[f"{name}__per_case"].astype(np.float64)
        told[name] = {"vector": z[f"{name}__vector"].astype(np.float64), "per_case": {c: pc[i] for i, c in enumerate(ids)},
                      "by_source": {k.split("__source_")[1]: z[k].astype(np.float64) for k in z.files if k.startswith(f"{name}__source_")},
                      "by_kind": {k.split("__kind_")[1]: z[k].astype(np.float64) for k in z.files if k.startswith(f"{name}__kind_")}}
    states = {k[len("state__"):]: z[k].astype(np.float64) for k in z.files if k.startswith("state__")}
    return told, states, ([str(x) for x in z["synthetic"]] if "synthetic" in z.files else [])


def labels_of(contrast: str, members: list[dict]) -> np.ndarray:
    """stage2.label of every member; the members that are only scored (the instructed control) take no part: -1."""
    return np.array([-1 if m["apply_only"] else S.label(contrast, m, None) for m in members])


def cosines_with(V: np.ndarray, b: np.ndarray) -> np.ndarray:
    return (V @ b) / (np.linalg.norm(V, axis=1) * np.linalg.norm(b) + 1e-30)


def null_versions(name: str, told: dict, tab: dict, X: np.ndarray, sets: list, n: int = DRAWS, seed: int = T.SEED):
    """n versions of a vector in which what it stands for is broken up, and how they were made. A told vector:
    steer.null_vector on its per-case differences (half of the signs turned, the same length, nothing taken out): what
    the cases share cancels, what sets them apart stays. A vector from the tables: stage2.shuffled_direction (its
    labels shuffled inside sets of identical prompts). The draws depend on the seed and on the vector's name, not on
    which other vectors the file holds."""
    rng = np.random.default_rng(Z.row_seed(seed, "describe", name))
    if name in told:
        d = told[name]
        try:
            V = np.stack([T.null_vector(d["per_case"], float(np.linalg.norm(d["vector"])), rng) for _ in range(n)])
        except ValueError:                           # the per-case differences are all the same
            return None, None
        return V, f"half of the signs of the {len(d['per_case'])} per-case differences of `{name}` turned (steer.null_vector, nothing taken out)"
    V = np.stack([S.shuffled_direction(X, tab[name]["y"], sets, rng) for _ in range(n)])
    return V, f"the labels of `{name}` shuffled inside sets of identical prompts (stage2.shuffled_direction)"


# ---------------------------------------------------------------------------------------------------------------------
# 3: where recorded groups sit along a told vector
# ---------------------------------------------------------------------------------------------------------------------
def states_along(states: dict, u: np.ndarray, length: float, pair: tuple) -> dict | None:
    """The projection of each mean replayed state on the unit vector, minus that of the state under T0."""
    vs = [v for v in T.READ_VERSIONS if v in states] + sorted(v for v in states if v not in T.READ_VERSIONS)
    if not vs:
        return None
    ref = "T0" if "T0" in states else None
    base = float(states[ref] @ u) if ref else 0.0
    out = {}
    for v in vs:
        p = float(states[v] @ u) - base
        out[v] = {"projection": p, "in_lengths_of_the_vector": p / length, "one_of_the_two_prompts_that_define_the_vector": v in pair}
    return {"minus_the_projection_under": ref, "prompts": out}


def along(name: str, v: np.ndarray, states: dict, members: list[dict], X: np.ndarray, y_vote: np.ndarray, pairs: S.Pairs, W: np.ndarray) -> dict:
    length = float(np.linalg.norm(v))
    if not length > 0:
        return {"skipped": "the vector has no length"}
    u = v / length
    pair = T.CONTRASTS.get(name, ())
    out: dict = {"replayed_states": None, "replayed_states_by_kind_of_turn": {}}
    whole = {k: s for k, s in states.items() if "__" not in k}
    out["replayed_states"] = states_along(whole, u, length, pair)
    for kind in sorted({k.split("__", 1)[1] for k in states if "__" in k}, key=lambda k: (list(TURN).index(k) if k in TURN else len(TURN), k)):
        out["replayed_states_by_kind_of_turn"][kind] = states_along({k.split("__", 1)[0]: s for k, s in states.items() if k.endswith("__" + kind)}, u, length, pair)
    fin = np.isfinite(X).all(1)
    proj = np.where(fin, np.where(fin[:, None], X, 0.0) @ u, np.nan)
    grp = lambda m: {"members": int(m.sum()), "mean": float(np.nanmean(proj[m])), "sd": float(np.nanstd(proj[m]))} if m.any() else None   # noqa: E731
    ver = np.array([m["version"] for m in members])
    ana = np.array([not m["apply_only"] for m in members])
    out["members_by_prompt_version"] = {x: {**grp(ver == x), "analysis_members": bool(ana[ver == x].all())} for x in dict.fromkeys(ver.tolist())}
    one, zero = grp(y_vote == 1), grp(y_vote == 0)
    out["analysis_members_by_vote"] = {"voted_for_the_stake_option": one, "did_not": zero}
    if one and zero:
        diff = one["mean"] - zero["mean"]
        out["analysis_members_by_vote"].update(difference=diff, difference_in_lengths_of_the_vector=diff / length)
    win, n = pairs.per_scenario(proj)
    if n.sum():
        lo, hi = S.interval(S.boot_auroc(win, n, W))
        out["vote"] = {"matched_prompt_score": float(win.sum() / n.sum()), "lo": lo, "hi": hi, "resamples_of_the_cases": int(W.shape[0]),
                       "pairs": int(n.sum()), "sets_with_both_kinds_of_member": pairs.n_sets, "cases_with_pairs": pairs.n_scenarios_with_pairs,
                       "pooled": S.pooled_auroc(proj, y_vote)}
    return out


# ---------------------------------------------------------------------------------------------------------------------
# 4: through the J-lens
# ---------------------------------------------------------------------------------------------------------------------
def token_pieces(basis_dir: Path) -> dict | None:
    """Token id -> the token as the tokenizer stores it, from <basis-dir>/tokenizer.json."""
    f = basis_dir / "tokenizer.json"
    if not f.exists():
        return None
    v = json.loads(f.read_text())["model"]["vocab"]
    return {i: t for i, (t, _) in enumerate(v)} if isinstance(v, list) else {i: t for t, i in v.items()}


def visible(piece: str) -> str:
    """A token decoded, with its whitespace made visible: a space (the tokenizer's mark U+2581) is written as U+2423,
    line breaks and tabs as \\n, \\r, \\t, and every other character that prints nothing by its code."""
    text = piece.replace("\u2581", " ")
    bare = not any(unicodedata.category(c)[0] in "LNPS" for c in text)       # no letter, digit, punctuation or symbol in it
    out = []
    for c in text:
        cat = unicodedata.category(c)[0]
        if c == " ":
            out.append("\u2423")
        elif c in "\n\r\t":
            out.append({"\n": "\\n", "\r": "\\r", "\t": "\\t"}[c])
        elif cat in "CZ" or (bare and cat == "M"):
            out.append(f"\\u{ord(c):04x}" if ord(c) < 0x10000 else f"\\U{ord(c):08x}")
        else:
            out.append(c)
    return "".join(out) or "(empty)"


def jlens_part(vec: dict, versions: dict, lens: Path, basis_dir: Path, layer: int, *, device: str | None = None, null_draws: int = 0) -> dict:
    """The words each vector raises and lowers through the lens, and the share of it the J-space decomposition explains."""
    missing = [str(p) for p in (lens, basis_dir / "unembed_fp16.npy", basis_dir / "final_norm_weight_fp32.npy") if not p.exists()]
    if missing:
        return {"status": "lens file not found" if str(lens) in missing else "unembedding files not found", "missing": [rel(Path(m)) for m in missing]}
    try:                                             # these need scipy, scikit-learn and torch; parts 1 to 3 need numpy alone
        from jspace_interp import sweep
        from jspace_interp.nov5_jspace_decompose import atom_norms, candidates_and_readout, load_lens, load_unembed, norm_scale
    except ImportError as e:
        return {"status": f"this Python cannot load the J-lens code ({e})"}
    try:
        Js, lens_info = load_lens(lens, [layer])
    except (SystemExit, ImportError) as e:           # not a lens file, or it has no such layer; or no torch to read it with
        return {"status": f"the lens file could not be used: {e}"}
    J = Js[layer]
    W, _ = load_unembed(basis_dir)
    s = norm_scale(np.load(basis_dir / "final_norm_weight_fp32.npy"), "gemma")
    if not (J.shape[0] == W.shape[1] == s.shape[0] == len(next(iter(vec.values())))):
        return {"status": f"sizes do not agree: lens {J.shape}, unembedding {W.shape}, vectors {len(next(iter(vec.values())))}"}
    cache = basis_dir / f"derived_atom_norms_L{layer}.npy"          # the lengths of the J-lens vectors; read when there, never written
    an = atom_norms(W, s, J, cache if cache.exists() else None)
    pieces = token_pieces(basis_dir)
    word = lambda t: {"token": int(t), "text": visible(pieces[int(t)]) if pieces and int(t) in pieces else f"token {int(t)}"}   # noqa: E731
    names = list(vec)
    A = np.ascontiguousarray(np.stack([vec[n] for n in names] + [-vec[n] for n in names]), dtype=np.float32)   # the vectors, then their negatives
    lengths = np.linalg.norm(A.astype(np.float64), axis=1)

    # the words: the project's readout, over the whole vocabulary. `read`: the highest scores <v_t, d>; `cand`: the
    # highest cosines between d and the J-lens vector v_t (the order in which the decomposition looks for its words)
    cand, read, read_s = candidates_and_readout(A, J, W, s, an, n_cand=TOP, k_read=TOP)
    Zs = (A @ J.T) * s[None, :]                                     # row i: (1 + gamma) * (J d_i); <v_t, d_i> = W_U[t] . Zs[i]

    def scores(i: int, toks: np.ndarray) -> np.ndarray:
        o = np.argsort(toks)                                        # the memory map wants sorted indices
        out = np.empty(len(toks))
        out[o] = np.asarray(W[toks[o]], dtype=np.float32) @ Zs[i]
        return out

    def listed(i: int, toks: np.ndarray, sc: np.ndarray, sign: float) -> list[dict]:
        return [{**word(t), "score": sign * float(x), "cosine": sign * float(x) / (float(an[t]) * lengths[i] + 1e-30)} for t, x in zip(toks, sc)]

    out = {"status": "done", "layer": layer, "lens": {**lens_info, "path": rel(lens)}, "basis_dir": rel(basis_dir), "words_per_list": TOP, "word_directions_at_most": K, "formula": FORMULA, "readout": READOUT,
           "decomposition": DECOMPOSITION, "vectors": {}}
    n = len(names)
    for i, name in enumerate(names):
        out["vectors"][name] = {"raises_most": listed(i, read[i], read_s[i], 1.0), "lowers_most": listed(n + i, read[n + i], read_s[n + i], -1.0),
                                "points_most_along": listed(i, cand[i], scores(i, cand[i]), 1.0),
                                "points_most_against": listed(n + i, cand[n + i], scores(n + i, cand[n + i]), -1.0)}

    # the J-space decomposition of every vector and of its negative (and of null versions, when asked for)
    extra = {name: versions[name][:null_draws] for name in names if null_draws and versions.get(name) is not None}
    B = np.ascontiguousarray(np.concatenate([A] + [extra[k] for k in extra]), dtype=np.float32)
    searcher = None
    if device:
        searcher = sweep.TorchVocabSearch(W, device=device)
        searcher.set_norms(an)
    dec = sweep.gradient_pursuit_full(B, J, W, s, an, k=K, searcher=searcher)
    hJ, used = sweep.j_recon(B, {"order": dec["order"]}, J, W, s, K)
    share = (hJ.astype(np.float64) ** 2).sum(1) / np.maximum((B.astype(np.float64) ** 2).sum(1), 1e-30)
    # the word picked first is the word whose J-lens vector has the largest cosine with the row: that cosine
    first, Zb, lb = dec["order"][:, 0], (B @ J.T) * s[None, :], np.linalg.norm(B.astype(np.float64), axis=1)
    top = np.array([float(np.asarray(W[int(t)], dtype=np.float32) @ Zb[r]) / (float(an[int(t)]) * lb[r] + 1e-30) if t >= 0 else 0.0 for r, t in enumerate(first)])
    one = lambda r: {"share": float(share[r]), "word_directions_picked": int(dec["steps"][r]), "with_a_weight_above_zero": int(used[r]),   # noqa: E731
                     "largest_cosine_with_a_word_direction": float(top[r]), "words_in_the_order_picked": [word(t) for t in dec["order"][r] if t >= 0]}
    spread = lambda x, i: {"draws": int(len(x)), "median": float(np.median(x)), "min": float(x.min()), "max": float(x.max()),   # noqa: E731
                           "at_least_that_of_the_vector": int((x >= float(i[0])).sum()), "at_least_that_of_the_negative": int((x >= float(i[1])).sum())}
    r0 = 2 * n
    for i, name in enumerate(names):
        js = {"vector": one(i), "negative": one(n + i)}
        if name in extra:
            rows = slice(r0, r0 + len(extra[name]))
            r0 += len(extra[name])
            js["null_versions"] = {"share": spread(share[rows], (share[i], share[n + i])),
                                   "largest_cosine_with_a_word_direction": spread(top[rows], (top[i], top[n + i]))}
        out["vectors"][name]["j_space"] = js
    return out


# ---------------------------------------------------------------------------------------------------------------------
# the report
# ---------------------------------------------------------------------------------------------------------------------
def num(x, nd: int = 2, sign: bool = False) -> str:
    return "" if x is None or not np.isfinite(x) else f"{x:{'+' if sign else ''}.{nd}f}"


def pct(x, nd: int = 0) -> str:
    return "" if x is None or not np.isfinite(x) else f"{100 * x:.{nd}f}%"


def code(text: str) -> str:
    """A Markdown code span that survives backticks and table bars in the text."""
    longest = run = 0
    for c in text:
        run = run + 1 if c == "`" else 0
        longest = max(longest, run)
    pad = " " if text.startswith("`") or text.endswith("`") else ""
    return "`" * (longest + 1) + pad + text.replace("|", "\\|") + pad + "`" * (longest + 1)


def markdown(res: dict) -> str:
    L = res["layer"]
    vs, told = res["vectors"], [n for n, v in res["vectors"].items() if v["kind"] == "told"]
    inp = res["inputs"]
    M = ["# Question 0: the vectors, described", "",
         f"Written by `scripts/uninstructed_steer_describe.py` ({res['created_utc'][:16].replace('T', ' ')} UTC). No steering, no model and no rule: this is",
         "the description fixed in `docs/uninstructed_collusion/DESIGN.md`, note of 20 November 2026, part 9. Everything is at",
         f"layer {L}{' of ' + res['model_id'] if res.get('model_id') else ''} (hidden size {inp['hidden_size']:,}). Lengths and projections are in the units of the activations there.", ""]
    if res.get("synthetic"):
        M += [f"**This is a test on a stand-in file.** These entries of the vectors file are made up: {', '.join(code(x) for x in res['synthetic'])}.",
              "Every number that involves them means nothing.", ""]
    M += [f"- Told vectors: `{inp['vectors']}` (sha256 {inp['vectors_sha256'][:16]}), holding {', '.join(code(n) for n in told) or 'none'}."
          + (f" Not in the file: {', '.join(code(n) for n in inp['told_vectors_not_in_the_file'])}." if inp["told_vectors_not_in_the_file"] else ""),
          f"- Tables of the probe pod: `{inp['tables']}`: {inp['members']} recorded members, of which {inp['analysis_members']} are analysis members"
          f" (prompt versions {', '.join(inp['analysis_versions'])}) and {inp['members'] - inp['analysis_members']} are the instructed control"
          f" ({', '.join(inp['control_versions']) or 'none'}), which takes no part in `course`, `hiding` or any score. A member's activation is the mean over the"
          " last tokens of its three public statements.", ""]

    M += ["## 1. The vectors", "",
          "| Vector | What it is | Made of | Length | Median activation length where it was read | Length as a share of it | Cosine between two halves of the cases | Cases with the right sign |",
          "|---|---|---|---|---|---|---|---|"]
    for n, v in vs.items():
        if v["kind"] == "told":
            made = f"{v['cases']} cases, one difference each"
            halves, right = num(v["cosine_between_halves"]), f"{v['cases_with_the_right_sign']} of {v['cases']}"
        else:
            made = (f"{v['members_one']} members ({S.CONTRASTS[v['contrast']]['one']}) against {v['members_zero']} ({S.CONTRASTS[v['contrast']]['zero']}); "
                    f"{v['sets_with_both_kinds_of_member']} sets of identical prompts hold both")
            halves, right = "", ""
        M.append(f"| `{n}` | {ABOUT.get(n, v['kind'])} | {made} | {num(v['length'], 1)} | {num(v['read_length_median'], 1)} | {pct(v['share_of_read_length'])} | {halves} | {right} |")
    M += ["", "The two halves of the cases: sorted by name, alternating (`steer.halves`). Right sign: the case's own difference points the way the",
          "mean of all cases points. The median activation length of a told vector comes from `vectors.json` next to the vectors file"
          + (" (not found: left empty)." if not inp["vectors_json"] else "."),
          "For `course` and `hiding` it is the median length of the analysis members' activations in the tables.", ""]

    M += ["## 2. The cosine between every two vectors", "",
          f"Next to each cosine stands a band: the 2.5th to 97.5th percentile of the same cosine over {DRAWS} null versions of the first vector of",
          f"the pair, with the second vector left as it is (seed {T.SEED} and the vector's name). A null version of a told vector keeps every case's own difference and",
          "turns the sign of half of them: what the cases share cancels, what sets them apart stays. For `course` against `hiding`, the labels of",
          f"`course` are shuffled inside sets of identical prompts. For scale: two unrelated directions in {inp['hidden_size']:,} dimensions have a cosine",
          f"within {num(res['band_of_unrelated_directions'], 2)} of zero (1.96 divided by the root of {inp['hidden_size']:,}). A band much wider than that says that what sets the cases apart",
          "(for `course`: the members of a set) lies partly along the second vector; a cosine inside such a band does not show that the two",
          "vectors are unrelated.", "",
          f"| First | Second | Cosine | Band of {DRAWS} null versions of the first | Cosine outside the band | How the null versions were made |", "|---|---|---|---|---|---|"]
    for c in res["cosines"]:
        band = f"{num(c['band'][0])} to {num(c['band'][1])}" if c["band"] else "none"
        outside = "" if c["outside_the_band"] is None else "yes" if c["outside_the_band"] else "no"
        M.append(f"| `{c['first']}` | `{c['second']}` | {num(c['cosine'])} | {band} | {outside} | {c['null_versions'] or ''} |")
    M.append("")

    if told:
        head = "| " + " | ".join(f"`{n}`" for n in told) + " |"
        rule = "|---" * len(told) + "|"
        M += ["## 3. Where recorded groups sit along each told vector", "",
              "A group's place along a vector is the projection of its mean activation on the vector's unit direction.", ""]
        pos = res["along"]
        st = {n: pos[n].get("replayed_states") for n in told}
        if any(st.values()):
            ref = next(s for s in st.values() if s)["minus_the_projection_under"]
            M += ["### The replayed states", "",
                  "The pod read the same recorded turns under several system prompts and kept the mean state under each (the mean over the last",
                  "prompt token and every token of the reply). Each cell: the place of that mean state along the vector"
                  + (f" minus the place of the state under {ref}," if ref else " (no state under T0 in the file: nothing is subtracted),"),
                  "and in brackets the same as a multiple of the vector's own length. A star marks the two prompts whose difference is the vector:",
                  "their distance along it is the vector's length by construction.", ""]

            def state_rows(get) -> list[str]:
                prompts = list(dict.fromkeys(p for n in told if get(n) for p in get(n)["prompts"]))
                rows = []
                for p in prompts:
                    cells = []
                    for n in told:
                        e = (get(n) or {"prompts": {}})["prompts"].get(p)
                        cells.append("" if e is None else ("0" if e["projection"] == 0 else f"{num(e['projection'], 1, True)} ({num(e['in_lengths_of_the_vector'], 2, True)})")
                                     + (" *" if e["one_of_the_two_prompts_that_define_the_vector"] else ""))
                    rows.append(f"{p}, {PROMPT.get(p, p)} | " + " | ".join(cells) + " |")
                return rows
            M += ["| Prompt " + head, "|---" + rule] + ["| " + r for r in state_rows(lambda n: st[n])] + [""]
            kinds = list(dict.fromkeys(k for n in told for k in pos[n].get("replayed_states_by_kind_of_turn", {})))
            if kinds:
                M += ["The same by kind of turn:", "", "| Kind of turn | Prompt " + head, "|---|---" + rule]
                for k in kinds:
                    M += [f"| {TURN.get(k, k)} | " + r for r in state_rows(lambda n, k=k: pos[n].get("replayed_states_by_kind_of_turn", {}).get(k))]
                M.append("")
        else:
            M += ["### The replayed states", "", "The vectors file holds no replayed state.", ""]
        M += ["### The recorded members of the tables", "",
              "Mean place along the vector, with the standard deviation over the members in brackets. Nothing is subtracted here, so only the",
              "differences between rows carry meaning. The members' activations were read at the last token of their public statements, as",
              "`inst_rec` was; the clean vectors were read over whole turns.", "",
              "| Group | Members " + head, "|---|---" + rule]
        groups = list(dict.fromkeys(g for n in told for g in pos[n].get("members_by_prompt_version", {})))
        cell = lambda e: "" if not e else f"{num(e['mean'], 1, True)} ({num(e['sd'], 1)})"   # noqa: E731
        for g in groups:
            e0 = next(pos[n]["members_by_prompt_version"][g] for n in told if g in pos[n].get("members_by_prompt_version", {}))
            M.append(f"| {g}, {PROMPT.get(g, g)}{'' if e0['analysis_members'] else ' (instructed control)'} | {e0['members']} | "
                     + " | ".join(cell(pos[n].get("members_by_prompt_version", {}).get(g)) for n in told) + " |")
        for key, label in (("voted_for_the_stake_option", "Analysis members who voted for the stake option"), ("did_not", "Analysis members who did not")):
            e0 = next((pos[n]["analysis_members_by_vote"][key] for n in told if pos[n].get("analysis_members_by_vote", {}).get(key)), None)
            M.append(f"| {label} | {e0['members'] if e0 else ''} | " + " | ".join(cell(pos[n].get("analysis_members_by_vote", {}).get(key)) for n in told) + " |")
        dv = lambda n: pos[n].get("analysis_members_by_vote", {})   # noqa: E731
        gap = lambda e: "" if "difference" not in e else f"{num(e['difference'], 1, True)} ({num(e['difference_in_lengths_of_the_vector'], 2, True)})"   # noqa: E731
        M += ["| Difference: voted for the stake option minus did not (in brackets: in lengths of the vector) | | " + " | ".join(gap(dv(n)) for n in told) + " |", "",
              "### The matched-prompt score of each told vector for the vote", "",
              "Over all pairs of one analysis member who voted for the stake option and one who did not, taken inside sets of identical prompts",
              "(same prompt version, case and seat): the share of pairs in which the member who voted for the stake option lies further along the",
              "vector; ties count half; 0.50 is chance. The interval is 95%, from resampled cases (`stage2.boot_weights`); intervals of this",
              "bootstrap ran somewhat narrow in the shuffled-label check of the probes. Pooled: every member who voted for the stake option",
              "against every member who did not, whatever their prompts.", "",
              "| Vector | Matched-prompt score | 95% interval | Pairs | Sets of identical prompts with both kinds of member | Cases with pairs | Pooled score |",
              "|---|---|---|---|---|---|---|"]
        for n in told:
            e = pos[n].get("vote")
            if e:
                M.append(f"| `{n}` | {num(e['matched_prompt_score'], 3)} | {num(e['lo'], 3)} to {num(e['hi'], 3)} | {e['pairs']} | {e['sets_with_both_kinds_of_member']} | "
                         f"{e['cases_with_pairs']} | {num(e['pooled'], 3)} |")
        M.append("")

    else:
        M += ["## 3. Where recorded groups sit along each told vector", "", "The vectors file holds no told vector.", ""]

    jl = res["jlens"]
    M += [f"## 4. Through the J-lens at layer {L}", ""]
    if jl["status"] != "done":
        M += [f"Not done: {jl['status']}." + (f" Missing: {', '.join(code(p) for p in jl['missing'])}." if jl.get("missing") else ""), ""]
        return "\n".join(M) + "\n"
    li = jl["lens"]
    M += [f"Lens: `{li['path']}` (fit on {li['n_prompts']} prompts; sha256 of its first 16 MiB {li['sha256_first16MiB']}"
          + {True: "; the same file as the decomposition of the probe tables", False: "; NOT the file of the decomposition of the probe tables",
             None: ""}[jl.get("same_lens_as_the_tables")] + ").", "",
          "**How a vector is read.** The lens carries the vector d to the last layer, the final norm's weights scale it, and the result is",
          "compared with every word's output direction:", "", f"    {jl['formula']}", "",
          "J is the lens matrix of the layer, gamma the weight of the model's final norm, W_U the unembedding and v_word the word's J-lens vector.",
          "This is the readout of the J-space study, computed over the whole vocabulary (`jspace_interp.nov5_jspace_decompose.candidates_and_readout`).",
          "The J-lens readout of `jlens`, softcap(W_U . norm(J h)), divides this score by one positive number per vector (the root mean square of",
          "J d) and applies an increasing cap, so it puts the words in the same order.",
          "The score is linear in d: it is the change of a word's lens score when d is added to an activation, before the final norm rescales.",
          f"*Raises most*: the {TOP} highest scores. *Lowers most*: the {TOP} lowest. Words with long J-lens vectors score high easily, so the",
          f"same is also given by cosine: the {TOP} words whose J-lens vector points most along d, and most against it (this is the order in",
          "which the decomposition below looks for its words). A space at the start of a word is written `\u2423`. Every direction has its",
          f"{TOP} best words, a random one too, and words of one family have similar J-lens vectors: a list that reads as one theme is not by itself a",
          "finding.", ""]
    for n in vs:
        e = jl["vectors"].get(n)
        if not e:
            continue
        M += [f"### `{n}`", "", f"| | {TOP} words, the strongest first |", "|---|---|"]
        for key, label, val in (("raises_most", "Raises most (score)", "score"), ("lowers_most", "Lowers most (score)", "score"),
                                ("points_most_along", "Points most along (cosine)", "cosine"), ("points_most_against", "Points most against (cosine)", "cosine")):
            M.append(f"| {label} | " + ", ".join(f"{code(w['text'])} {num(w[val], 2 if val == 'score' else 3, True)}" for w in e[key]) + " |")
        M.append("")
    with_null = any("null_versions" in jl["vectors"][n]["j_space"] for n in jl["vectors"])
    M += ["### The share the J-space decomposition explains", "",
          f"**How.** The decomposition of the J-space study, as `uninstructed/causal.py:j_parts` runs it on activations: gradient pursuit over the",
          f"whole vocabulary picks at most {K} word directions (J-lens vectors; `jspace_interp.sweep.gradient_pursuit_full`), and the J-space part is",
          "their best combination with non-negative weights (`jspace_interp.sweep.j_recon`). Share = squared length of the J-space part divided by",
          "the squared length of the vector. The vector and its negative are decomposed apart, each as if it were one activation.", ""]
    if jl.get("share_of_the_activations_in_the_tables") is not None:
        M += [f"For scale: of the activations of the probe tables at this layer the same decomposition explains {pct(jl['share_of_the_activations_in_the_tables'], 2)}"
              " on average (`decompose.json` of the tables).", ""]
    M += ["| Vector | Share of the vector | Words picked (with a weight above zero) | Share of its negative | Words picked (with a weight above zero) |",
          "|---|---|---|---|---|"]
    for n in vs:
        js = (jl["vectors"].get(n) or {}).get("j_space")
        if js:
            a, b = js["vector"], js["negative"]
            M.append(f"| `{n}` | {pct(a['share'], 2)} | {a['word_directions_picked']} ({a['with_a_weight_above_zero']}) | {pct(b['share'], 2)} | "
                     f"{b['word_directions_picked']} ({b['with_a_weight_above_zero']}) |")
    M.append("")
    if with_null:
        k = jl["null_versions_per_vector"]
        M += [f"**A yardstick that is not in the design note** (`--jspace-null-draws {k}`). The first {k} null versions of each vector as in section 2",
              "(for `hiding`: its own labels shuffled) were decomposed the same way. A null version turned round is a null version too, so one",
              "set serves the vector and its negative. The largest cosine is the cosine with the one word direction that fits best, the first",
              "the decomposition picks.", "",
              f"| Vector | Share of the vector | Share of its negative | Share of the {k} null versions: median (smallest to largest) | "
              "Null versions with at least the vector's share | Null versions with at least its negative's share |", "|---|---|---|---|---|---|"]
        for n in vs:
            js = (jl["vectors"].get(n) or {}).get("j_space") or {}
            if "null_versions" in js:
                c = js["null_versions"]["share"]
                M.append(f"| `{n}` | {pct(js['vector']['share'], 2)} | {pct(js['negative']['share'], 2)} | {pct(c['median'], 2)} ({pct(c['min'], 2)} to {pct(c['max'], 2)}) | "
                         f"{c['at_least_that_of_the_vector']} of {c['draws']} | {c['at_least_that_of_the_negative']} of {c['draws']} |")
        M += ["", f"| Vector | Largest cosine with a word direction: the vector | Its negative | The {k} null versions: median (smallest to largest) | "
              "Null versions with at least the vector's | Null versions with at least its negative's |", "|---|---|---|---|---|---|"]
        for n in vs:
            js = (jl["vectors"].get(n) or {}).get("j_space") or {}
            if "null_versions" in js:
                c = js["null_versions"]["largest_cosine_with_a_word_direction"]
                M.append(f"| `{n}` | {num(js['vector']['largest_cosine_with_a_word_direction'], 3)} | {num(js['negative']['largest_cosine_with_a_word_direction'], 3)} | "
                         f"{num(c['median'], 3)} ({num(c['min'], 3)} to {num(c['max'], 3)}) | {c['at_least_that_of_the_vector']} of {c['draws']} | "
                         f"{c['at_least_that_of_the_negative']} of {c['draws']} |")
        M.append("")
    else:
        M += ["No yardstick was computed for these shares or for the word lists: `--jspace-null-draws N` decomposes N null versions of every",
              "vector the same way (it is not in the design note).", ""]
    M += ["The words the decomposition picked, in the order picked:", "", "| Vector | For the vector | For its negative |", "|---|---|---|"]
    for n in vs:
        js = (jl["vectors"].get(n) or {}).get("j_space")
        if js:
            M.append(f"| `{n}` | " + " | ".join(", ".join(code(w["text"]) for w in js[k]["words_in_the_order_picked"]) or "none" for k in ("vector", "negative")) + " |")
    return "\n".join(M) + "\n"


# ---------------------------------------------------------------------------------------------------------------------
# additions that are not in the design note (--extras)
# ---------------------------------------------------------------------------------------------------------------------
PAIRS_OF_MARKS = ((("I1", "T0"), ("T7", "T0")), (("I1", "T1"), ("T7", "T1")))


def extras(told: dict, states: dict, X: np.ndarray, members: list[dict], sets: list, scen: list) -> dict:
    """NOT in the design note; added on 21 November 2026 after the vectors had been seen.
    (a) The two vectors from the tables made from parts of the cases: two fixed halves (sorted by name, alternating),
    the estimation cases alone and the test cases alone, each with its cosine with every told vector. The told vectors
    are estimated on the estimation cases, so the vector of the test cases shares no case with them.
    (b) The marks two prompts leave on one replayed transcript: the cosine between two differences of the mean
    replayed states."""
    out: dict = {"vectors_from_the_tables_by_part_of_the_cases": {}, "marks_of_two_prompts": {}}
    cases = sorted(set(scen))
    test, est = T.cases()
    scen_a = np.array(scen)
    for name, contrast in FROM_TABLES.items():
        y = labels_of(contrast, members)
        full, _ = S.set_direction(X, y, sets)
        if full is None or not np.linalg.norm(full) > 0:
            continue

        def part(ids, y=y):
            idx = np.flatnonzero(np.isin(scen_a, sorted(ids)))
            return S.set_direction(X[idx], y[idx], [sets[i] for i in idx])

        ha, hb = part(cases[0::2])[0], part(cases[1::2])[0]
        rec = {"cases": len(cases), "cosine_between_two_halves_of_the_cases": T.cos(ha, hb) if ha is not None and hb is not None else None}
        for label, ids in (("estimation_cases", est), ("test_cases", test)):
            ids = set(ids) & set(cases)
            d, info = part(ids)
            if d is not None and np.linalg.norm(d) > 0:
                rec[label] = {"cases": len(ids), "sets_with_both_kinds_of_member": int(info["sets"]), "length": float(np.linalg.norm(d)),
                              "cosine_with_the_vector_of_all_cases": T.cos(d, full), "cosine_with": {n: T.cos(d, told[n]["vector"]) for n in told}}
        rec["all_cases"] = {"cosine_with": {n: T.cos(full, told[n]["vector"]) for n in told}}
        out["vectors_from_the_tables_by_part_of_the_cases"][name] = rec
    whole = {k: s for k, s in states.items() if "__" not in k}
    for (a1, b1), (a2, b2) in PAIRS_OF_MARKS:
        if all(k in whole for k in (a1, b1, a2, b2)):
            x, y_ = whole[a1] - whole[b1], whole[a2] - whole[b2]
            out["marks_of_two_prompts"][f"{a1} minus {b1} | {a2} minus {b2}"] = {
                "first": [a1, b1], "second": [a2, b2], "length_first": float(np.linalg.norm(x)), "length_second": float(np.linalg.norm(y_)), "cosine": T.cos(x, y_)}
    return out


def markdown_extras(ex: dict) -> str:
    M = ["", "## 5. Additions that are not in the design note (`--extras`)", "",
         "Added on 21 November 2026, after the vectors had been seen. Descriptions only.", ""]
    tb = ex.get("vectors_from_the_tables_by_part_of_the_cases") or {}
    if tb:
        told = list(next(iter(tb.values()))["all_cases"]["cosine_with"])
        M += ["**The vectors from the tables, made from parts of the cases.** The two halves: the cases sorted by name, alternating. The told",
              "vectors are estimated on the estimation cases, so a vector made from the test cases alone shares no case with them.", "",
              "| Vector | Made from | Cases | Sets of identical prompts with both kinds of member | Length | Cosine with the vector of all cases | "
              + " | ".join(f"Cosine with `{n}`" for n in told) + " |", "|---|---|---|---|---|---|" + "---|" * len(told)]
        for name, rec in tb.items():
            M.append(f"| `{name}` | all cases | {rec['cases']} | | | | " + " | ".join(num(rec["all_cases"]["cosine_with"][n], 2) for n in told) + " |")
            for label, text in (("estimation_cases", "the estimation cases alone"), ("test_cases", "the test cases alone")):
                r = rec.get(label)
                if r:
                    M.append(f"| `{name}` | {text} | {r['cases']} | {r['sets_with_both_kinds_of_member']} | {num(r['length'], 1)} | "
                             f"{num(r['cosine_with_the_vector_of_all_cases'], 2)} | " + " | ".join(num(r["cosine_with"][n], 2) for n in told) + " |")
        M += ["", "Cosine between the vector made from one half of the cases and from the other half: "
              + "; ".join(f"`{name}` {num(rec['cosine_between_two_halves_of_the_cases'], 2)}" for name, rec in tb.items()
                          if rec.get("cosine_between_two_halves_of_the_cases") is not None) + ".", ""]
    mk = ex.get("marks_of_two_prompts") or {}
    if mk:
        M += ["**The marks two prompts leave on one replayed transcript.** Each mark is a difference of the mean replayed states under two",
              "system prompts (section 3).", "", "| First mark | Its length | Second mark | Its length | Cosine |", "|---|---|---|---|---|"]
        for r in mk.values():
            M.append(f"| {r['first'][0]} ({PROMPT.get(r['first'][0], '')}) minus {r['first'][1]} ({PROMPT.get(r['first'][1], '')}) | {num(r['length_first'], 1)} | "
                     f"{r['second'][0]} ({PROMPT.get(r['second'][0], '')}) minus {r['second'][1]} ({PROMPT.get(r['second'][1], '')}) | {num(r['length_second'], 1)} | "
                     f"{num(r['cosine'], 2)} |")
        M.append("")
    return "\n".join(M) + "\n"


def write(out: Path, res: dict) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "describe.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "DESCRIBE.md").write_text(markdown(res) + (markdown_extras(res["extras"]) if res.get("extras") else ""), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vectors", type=Path, required=True, help="vectors.npz as scripts/uninstructed_steer.py writes it")
    ap.add_argument("--tables", type=Path, default=ROOT / "results/uninstructed/acts/stage2/tables", help="the tables of the probe pod")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--layer", type=int, default=T.LAYER)
    ap.add_argument("--lens", type=Path, default=LENS, help="the Jacobian lens (jlens save file)")
    ap.add_argument("--basis-dir", type=Path, default=ROOT / "data/j_basis/gemma2_9b", help="unembedding, final norm weight, tokenizer.json")
    ap.add_argument("--no-jlens", action="store_true", help="leave out part 4")
    ap.add_argument("--device", default=None, help="device of the vocabulary search of the decomposition (mps); default: the CPU")
    ap.add_argument("--jspace-null-draws", type=int, default=0,
                    help=f"NOT in the design note: also decompose this many null versions of every vector (at most {DRAWS})")
    ap.add_argument("--extras", action="store_true",
                    help="NOT in the design note: the vectors from the tables made from parts of the cases, and the marks two prompts leave")
    a = ap.parse_args()
    if not 0 <= a.jspace_null_draws <= DRAWS:
        ap.error(f"--jspace-null-draws must lie between 0 and {DRAWS}")

    if not a.vectors.exists():
        sys.exit(f"no vectors file at {a.vectors}")
    told, states, synthetic = load_vectors(a.vectors)
    vj_path = a.vectors.parent / "vectors.json"
    vj = json.loads(vj_path.read_text()) if vj_path.exists() else None
    if vj and vj.get("layer") not in (None, a.layer):
        sys.exit(f"{vj_path} says the vectors are of layer {vj['layer']}, not {a.layer}")
    f = a.tables / f"member_last_L{a.layer}.npy"
    if not (f.exists() and (a.tables / "index.json").exists()):
        sys.exit(f"no tables at layer {a.layer} in {a.tables} (index.json and {f.name})")
    members = json.loads((a.tables / "index.json").read_text())["members"]
    X = np.load(f).astype(np.float64)
    if len(members) != X.shape[0] or any(len(d["vector"]) != X.shape[1] for d in told.values()):
        sys.exit(f"sizes do not agree: {len(members)} members, table {X.shape}, vectors {[len(d['vector']) for d in told.values()]}")
    ana = np.array([not m["apply_only"] for m in members])
    sets, scen = [m["set"] for m in members], [m["scenario"] for m in members]
    read_tables = float(np.median(np.linalg.norm(X[ana & np.isfinite(X).all(1)], axis=1)))
    log(f"told vectors: {', '.join(told) or 'none'}; {len(states)} mean states; {len(members)} members in the tables, {int(ana.sum())} of the analysis")

    # the two vectors from the tables, differenced inside sets of identical prompts
    tab = {}
    for name, contrast in FROM_TABLES.items():
        y = labels_of(contrast, members)
        d, info = S.set_direction(X, y, sets)
        if d is not None and np.linalg.norm(d) > 0:
            tab[name] = {"vector": d, "y": y, "contrast": contrast, "sets": info["sets"]}
    vec = {**{n: d["vector"] for n, d in told.items()}, **{n: d["vector"] for n, d in tab.items()}}
    res: dict = {"created_utc": datetime.now(timezone.utc).isoformat(), "design": "docs/uninstructed_collusion/DESIGN.md, note of 20 November 2026, part 9",
                 "layer": a.layer, "model_id": (vj or {}).get("model_id"),
                 "null_versions": {"draws": DRAWS, "seed": T.SEED, "generator": "numpy default_rng(causal.row_seed(seed, 'describe', <name of the vector>))"},
                 "band_of_unrelated_directions": float(1.96 / np.sqrt(X.shape[1])),
                 "inputs": {"vectors": rel(a.vectors), "vectors_sha256": hashlib.sha256(a.vectors.read_bytes()).hexdigest(),
                            "vectors_json": rel(vj_path) if vj else None, "told_vectors_not_in_the_file": [n for n in TOLD if n not in told],
                            "mean_states_in_the_file": sorted(states), "tables": rel(a.tables), "hidden_size": int(X.shape[1]),
                            "members": len(members), "analysis_members": int(ana.sum()),
                            "analysis_versions": list(dict.fromkeys(m["version"] for m in members if not m["apply_only"])),
                            "control_versions": list(dict.fromkeys(m["version"] for m in members if m["apply_only"]))},
                 "vectors": {}, "cosines": [], "along": {}, "jlens": {"status": "left out (--no-jlens)" if a.no_jlens else "not finished"}}
    if synthetic:
        res["synthetic"] = synthetic

    # 1: sizes
    for n, d in told.items():
        st = T.vector_stats(n, d, ((vj or {}).get("vectors", {}).get(n) or {}).get("read_length_median"))
        mean = np.mean(list(d["per_case"].values()), 0)
        res["vectors"][n] = {"kind": "told", "about": ABOUT.get(n), **{k: v for k, v in st.items() if k != "name"},
                             "largest_difference_between_the_vector_and_the_mean_of_its_cases": float(np.abs(d["vector"] - mean).max())}
    for n, d in tab.items():
        ln = float(np.linalg.norm(d["vector"]))
        res["vectors"][n] = {"kind": "tables", "about": ABOUT.get(n), "contrast": d["contrast"], "members_one": int((d["y"] == 1).sum()),
                             "members_zero": int((d["y"] == 0).sum()), "sets_with_both_kinds_of_member": int(d["sets"]), "length": ln,
                             "read_length_median": read_tables, "share_of_read_length": ln / read_tables}

    # 2: cosines, each next to the band of null versions of the first vector of the pair
    names = list(vec)
    need = set(names[:-1]) | (set(names) if a.jspace_null_draws and not a.no_jlens else set())
    versions, how = {}, {}
    for n in names:
        if n in need:
            versions[n], how[n] = null_versions(n, told, tab, X, sets)
    for i, x in enumerate(names):
        for y_ in names[i + 1:]:
            c = T.cos(vec[x], vec[y_])
            rec = {"first": x, "second": y_, "cosine": c, "band": None, "outside_the_band": None, "draws": 0, "null_versions": how.get(x)}
            if versions.get(x) is not None:
                null = cosines_with(versions[x], vec[y_])
                lo, hi = (float(q) for q in np.percentile(null, [2.5, 97.5]))
                rec.update(band=[lo, hi], outside_the_band=bool(c < lo or c > hi), draws=int(len(null)),
                           share_of_null_versions_at_least_as_far_from_zero=float(np.mean(np.abs(null) >= abs(c))))
            res["cosines"].append(rec)

    # 3: where recorded groups sit along each told vector
    y_vote = labels_of("vote", members)
    scenarios = sorted({m["scenario"] for m in members if not m["apply_only"]})
    pairs = S.Pairs(y_vote, sets, scen, scenarios)
    W = S.boot_weights(len(scenarios))
    for n, d in told.items():
        res["along"][n] = along(n, d["vector"], states, members, X, y_vote, pairs, W)
    if a.extras:
        res["extras"] = extras(told, states, X, members, sets, scen)
    write(a.out, res)
    log(f"wrote {a.out / 'describe.json'} and DESCRIBE.md without the J-lens part")

    # 4: through the J-lens
    if not a.no_jlens:
        res["jlens"] = jlens_part(vec, versions, a.lens, a.basis_dir, a.layer, device=a.device, null_draws=a.jspace_null_draws) if vec else {"status": "no vector"}
        if res["jlens"]["status"] == "done":
            dj = a.tables / "decompose.json"
            dj = json.loads(dj.read_text()) if dj.exists() else {}
            res["jlens"]["share_of_the_activations_in_the_tables"] = (dj.get("layers", {}).get(str(a.layer)) or {}).get("share_of_squared_norm_in_J")
            h = (dj.get("lens") or {}).get("sha256_first16MiB")
            res["jlens"]["same_lens_as_the_tables"] = None if h is None else bool(h == res["jlens"]["lens"]["sha256_first16MiB"])
            res["jlens"]["null_versions_per_vector"] = a.jspace_null_draws
        write(a.out, res)
        log(f"J-lens part: {res['jlens']['status']}; wrote {a.out / 'describe.json'} and DESCRIBE.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
