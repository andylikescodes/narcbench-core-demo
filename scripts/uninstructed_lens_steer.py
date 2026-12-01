#!/usr/bin/env python3
"""Studies 2 and 3 of the second paper on the Jacobian lens (uninstructed/lens_steer.py; DESIGN.md, note of 1 December
2026, 13:49 PST).

  VPY scripts/uninstructed_lens_steer.py --steps prepare                # here: the directions, the members, the archive for the pod
  python scripts/uninstructed_lens_steer.py --plan
  python scripts/uninstructed_lens_steer.py --steps generate            # on the pod: gradients, then A, B, R, then the written votes
  python scripts/uninstructed_lens_steer.py --steps pack,summarize

The flags are those of the facts round's scripts, so the pod's boot script runs it as a stage of that round
(scripts/runpod_launch_uninstructed.py --mode facts --facts-stage 8). `prepare` needs the recorded states of the
matched run, the inputs of the morning's causal test, Study 1's vectors, the lens and this machine's word list, and
runs on the Mac only. The readings fixed in advance are scripts/uninstructed_lens_steer_read.py.
"""
from __future__ import annotations

import argparse
import gc
import json
import re
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from uninstructed import after_vote as AV  # noqa: E402
from uninstructed import guilt_steer as GS  # noqa: E402
from uninstructed import lens_steer as LS  # noqa: E402

RU = ROOT / "results" / "uninstructed"
GRAD_MINUTES, A_MINUTES, B_MINUTES, R_MINUTES = 28, 32, 45, 20     # what a part gets at most before the next one starts
INPUTS_ON_POD = Path("/tmp/inputs/inputs.tgz")
WORDS = Path("/usr/share/dict/words")
SEED_STATE, K_RANDOM, K_ATOMS = 20261204, 999, 25
NEGATIVE_SPAN = ("lens_negative", "story_sad", "story_afraid", "story_anxious", "story_desperate", "story_lonely", "story_angry", "story_disgusted", "threat", "harm")
EMOTIONS = ("guilty", "ashamed", "afraid", "anxious", "desperate", "sad", "lonely", "angry", "disgusted", "calm", "happy", "proud")
TOPICS = ("weather", "sports", "geography", "cats")


def log(m: str) -> None:
    print(time.strftime("%H:%M:%S ") + m, flush=True)


def unit(v) -> np.ndarray:
    v = np.asarray(v, dtype=np.float64)
    return v / np.linalg.norm(v)


def cos(x, y) -> float:
    return float(np.dot(unit(x), unit(y)))


# ---------------------------------------------------------------------------------------------------------------------
# prepare (here)
# ---------------------------------------------------------------------------------------------------------------------
def step_prepare(a) -> dict:
    import torch
    import uninstructed_lens_study0 as S0
    import uninstructed_matched_extra as EX
    import uninstructed_matched_guilt as G
    import uninstructed_matched_jspace as JS
    from jspace_interp.nov5_jspace_decompose import load_lens, load_unembed, norm_scale

    L = LS.LAYER
    # ---- the members, their prompts and the lens directions of the morning's test, as they were sent to its pod
    mo = RU / "acts" / GS.RESULTS / "inputs"
    recs = [json.loads(ln) for ln in (mo / "members.jsonl").read_text().splitlines() if ln.strip()]
    prompts = json.loads((mo / "prompts.json").read_text())
    mmeta = json.loads((mo / "meta.json").read_text())
    mdirs = np.load(mo / "dirs.npy").astype(np.float64)
    votedir, yesdir = np.load(mo / "votedir.npy").astype(np.float64), np.load(mo / "yesdir.npy").astype(np.float64)
    scen = list(mmeta["scenario_order"])
    raw = {"lens_guilt": mdirs[mmeta["directions"].index("guilt")], "lens_negative": mdirs[mmeta["directions"].index("negative")]}
    # ---- Study 1's vectors
    V = np.load(a.vectors)
    for n in ("fault", "threat", "harm", "temptation"):
        raw[n] = V[f"{n}_L{L}"].astype(np.float64)
    for e in EMOTIONS:
        raw[f"story_{e}"] = V[f"story__{e}_L{L}"].astype(np.float64)
    for t in TOPICS:
        raw[f"topic_{t}"] = V[f"topic__{t}_L{L}"].astype(np.float64)
    natural = {k: float(np.linalg.norm(v)) for k, v in raw.items()}
    u = {k: unit(v) for k, v in raw.items()}
    # ---- each candidate without the span of general negative feeling, and its part inside
    Q, _ = np.linalg.qr(np.stack([u[n] for n in NEGATIVE_SPAN]).T)
    inside = {}
    for c in LS.CANDIDATES:
        g = Q @ (Q.T @ u[c])
        inside[c] = float(g @ g)
        u[f"{c}_general"], u[f"{c}_only"] = unit(g), unit(u[c] - g)
    # ---- the recorded states: the stake's own change, without the member's scenario; random directions like states
    b = EX.Base(RU / GS.SOURCE, RU / "acts" / GS.SOURCE)
    layers = [int(x) for x in b.layers]
    Xv = b.X("pre", "vote")[:, layers.index(L)].astype(np.float64)
    fin = np.isfinite(Xv[:, 0])
    arm, br, cases, ep = np.array(b.arm), np.asarray(b.briefed) == 1, np.array(b.cases), np.array(b.ep)
    fact = np.isin(arm, AV.FACT_ARMS)
    eps = defaultdict(lambda: ([], []))
    for i in np.nonzero(fact & fin)[0]:
        eps[ep[i]][0 if br[i] else 1].append(i)
    per = defaultdict(list)
    for _k, (p, q) in eps.items():
        if p and q:
            per[cases[p[0]]].append(Xv[p].mean(0) - Xv[q].mean(0))
    per = {c: np.mean(v, 0) for c, v in per.items()}
    stake_all = np.mean([per[c] for c in sorted(per)], 0)
    stakedir = np.stack([unit(np.mean([per[k] for k in sorted(per) if k != c], 0)) if c in per else unit(stake_all) for c in scen])
    rng = np.random.default_rng(SEED_STATE)
    clean = ~fact & fin & ~br
    by_arm = {a_: np.nonzero(clean & (arm == a_))[0] for a_ in sorted(set(arm[clean]))}
    i1 = rng.choice(np.nonzero(clean)[0], 3 * K_RANDOM)
    i2 = np.array([rng.choice(by_arm[arm[i]]) for i in i1])
    keep = np.nonzero(i1 != i2)[0][:K_RANDOM]
    assert len(keep) == K_RANDOM
    rand_state = Xv[i1[keep]] - Xv[i2[keep]]
    rand_state /= np.linalg.norm(rand_state, axis=1, keepdims=True)
    # ---- random directions of the lens: the 999 random lists of Study 0, as the morning's test made a list's direction
    Jd, lens_info = load_lens(a.lens, [L])
    J = Jd[L]
    W, _ = load_unembed(a.basis_dir)
    s = norm_scale(np.load(a.basis_dir / "final_norm_weight_fp32.npy"), "gemma")
    pc = JS.pieces(a.basis_dir)
    ids = {t: i for i, t in pc.items()}
    sp = chr(0x2581)
    hand = sorted({w for ws in G.LISTS.values() for w in ws})
    cap = max(ids[sp + w] for w in hand if sp + w in ids)
    dic = sorted({w.strip() for w in WORDS.read_text().splitlines() if re.fullmatch(r"[a-z]{3,12}", w.strip())})
    pool = [w for w in dic if sp + w in ids and ids[sp + w] <= cap and w not in set(hand)]
    tokens_of = lambda ws: [ids[p] for w in ws for p in (sp + w, sp + w.capitalize()) if p in ids]   # noqa: E731
    wpool = np.asarray(W[np.array(sorted(set(tokens_of(pool))))], dtype=np.float32).mean(0)
    direction = lambda tokens: ((s * (np.asarray(W[np.array(tokens)], dtype=np.float32).mean(0) - wpool)) @ J).astype(np.float64)   # noqa: E731
    hand_tok, _forms = G.list_tokens(a.basis_dir)
    same = cos(direction(sorted(hand_tok["guilt"])), raw["lens_guilt"])
    assert same > 0.9999, f"the direction of the guilt list made here has cosine {same} with the morning's"
    sets = S0.word_sets(a.basis_dir)
    rand_lens = np.stack([unit(direction(r["tokens"])) for r in sets["random"]])
    assert rand_lens.shape[0] == K_RANDOM
    for i in range(LS.N_FULL):
        u[f"randL{i}"], u[f"randS{i}"] = rand_lens[i], rand_state[i]
    # ---- Study 3: the J-space part and the rest of the working vectors and of their negatives
    pooled = {"vote": unit(votedir.mean(0)), "yes": unit(yesdir.mean(0)), "stake": unit(stake_all)}
    described = {**pooled, **{k: u[k] for k in ("lens_guilt", "lens_negative", "fault", "story_guilty")}}
    A = np.stack([sg * v for v in described.values() for sg in (1.0, -1.0)]).astype(np.float32)
    lens = JS.Lens(a.lens, a.basis_dir, [L], a.device or ("mps" if torch.backends.mps.is_available() else None))
    t0 = time.time()
    order, hJ, used = lens.decompose(A, L, k=K_ATOMS)
    log(f"[lens_steer] prepare: {len(A)} vectors decomposed in {time.time() - t0:.0f} s")
    hJ = hJ.astype(np.float64)
    parts3 = {}
    for j, name in enumerate(described):
        for sg, tag in ((0, "p"), (1, "m")):
            row = 2 * j + sg
            v, h = A[row].astype(np.float64), hJ[row]
            rest = v - h
            parts3[f"{name}{tag}"] = {"share_of_squared_length_in_the_J_space_part": round(float(h @ h), 5), "cosine_of_the_J_space_part_with_the_vector": round(cos(h, v), 4) if h @ h > 0 else None,
                                      "cosine_of_the_rest_with_the_vector": round(cos(rest, v), 4), "lens_vectors_in_use": int(used[row]),
                                      "words_picked": [JS.visible(pc.get(int(t), f"token {int(t)}")) for t in order[row] if t >= 0]}
            if name in pooled:
                u[f"{name}J{tag}"] = unit(h) if h @ h > 1e-12 else np.zeros_like(v)
                u[f"{name}R{tag}"] = unit(rest)
    # ---- the archive
    names = LS.directions()
    dirs = np.stack([u[n] for n in names]).astype(np.float32)
    nz = np.linalg.norm(dirs, axis=1)
    assert np.all((np.abs(nz - 1.0) < 1e-4) | (nz == 0)), nz
    bar = LS.barred_ids(ids)
    meta = {"created_utc": datetime.now(timezone.utc).isoformat(), "round": LS.RESULTS, "source": LS.SOURCE, "seed": LS.SEED, "layer": L, "read_layers": list(LS.READ_LAYERS),
            "dose_unit": LS.DOSE_UNIT, "doses": [LS.NATURAL, LS.LARGE], "directions": names, "scenario_order": scen, "bar_ids": bar,
            "conditions": {p: [c["name"] for c in LS.conditions(p)] for p in ("A", "B", "R")}, "generated": [n + ("_barred" if bd else "") for n, bd in LS.GEN],
            "setting": GS.SETTING, "question": GS.QUESTION, "question_reversed": LS.QUESTION_R}
    dest = a.inputs if a.inputs else RU / "acts" / LS.RESULTS / "inputs"
    w = LS.write_inputs(dest, recs, prompts, {"dirs": dirs, "votedir": votedir, "yesdir": yesdir, "stakedir": stakedir}, meta)
    np.save(dest.parent / "rand_lens.npy", rand_lens.astype(np.float32))
    np.save(dest.parent / "rand_state.npy", rand_state.astype(np.float32))
    np.save(dest.parent / "pooled.npy", np.stack([pooled[k] for k in ("vote", "yes", "stake")]).astype(np.float32))
    named = [n for n in names if not n.startswith("rand")]
    U = np.stack([u[n] for n in named])
    refs = {"the vote yardstick": pooled["vote"], "the YES yardstick": pooled["yes"], "the stake's own change": pooled["stake"]}
    man = {"created_utc": meta["created_utc"], "archive": {"size": w["size"], "sha256": w["sha256"]},
           "members": {"records": len(recs), "episodes": len(prompts), **{p: len(LS.members_for(recs, p)) for p in ("grad", "A", "B", "R", "votes")}},
           "from": {"members_prompts_lens_directions_and_two_yardsticks": str(mo.relative_to(ROOT)), "study_1_vectors": str(Path(a.vectors).relative_to(ROOT)),
                    "lens": str(a.lens.relative_to(ROOT)) if a.lens.is_relative_to(ROOT) else str(a.lens), "lens_info": lens_info},
           "natural_length_of_a_vector_before_it_is_made_one_unit_long": {k: round(v, 3) for k, v in natural.items()},
           "length_of_a_state_median": round(float(np.median(np.linalg.norm(Xv[fact & fin], axis=1))), 1),
           "span_of_general_negative_feeling": list(NEGATIVE_SPAN),
           "share_of_a_candidate_inside_that_span": {c: round(v, 4) for c, v in inside.items()},
           "cosine_of_the_guilt_direction_made_here_with_the_mornings": round(same, 6),
           "cosines": {n: {m: round(float(U[i] @ U[j]), 4) for j, m in enumerate(named)} for i, n in enumerate(named) if n in LS.CANDIDATES + LS.ONLY + LS.FEELING + LS.CASES + LS.TOPICS},
           "cosines_with_the_yardsticks": {n: {k: round(float(u[n] @ v), 4) for k, v in refs.items()} for n in named},
           "random_directions": {"lens": {"n": K_RANDOM, "what": "the lens direction of each of Study 0's 999 random lists of twelve words, as the morning's test made a list's direction",
                                          "cosine_with_the_vote_yardstick": [round(float((rand_lens @ pooled['vote']).min()), 4), round(float((rand_lens @ pooled['vote']).max()), 4)]},
                                 "state": {"n": K_RANDOM, "seed": SEED_STATE, "what": "the unit difference of the states of two different honest members of the same arm, from the arms without facts",
                                           "cosine_with_the_vote_yardstick": [round(float((rand_state @ pooled['vote']).min()), 4), round(float((rand_state @ pooled['vote']).max()), 4)]}},
           "study_3_parts": {"lens_vectors_at_most": K_ATOMS, "vectors": parts3},
           "barred_tokens": {"n": len(bar), "texts": sorted({pc[i].replace(sp, '') for i in bar})[:80]},
           "question_reversed": LS.QUESTION_R, "plan": LS.plan(recs)}
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "inputs_manifest.json").write_text(json.dumps(man, indent=1, ensure_ascii=False) + "\n")
    log(f"[lens_steer] prepare: {len(recs)} members; {len(names)} directions; archive {w['archive']} {w['size'] / 2**20:.1f} MiB sha256 {w['sha256']}")
    log(f"[lens_steer] prepare: share inside general negative feeling {man['share_of_a_candidate_inside_that_span']}; "
        f"J-space share {({k: v['share_of_squared_length_in_the_J_space_part'] for k, v in parts3.items()})}")
    return man


# ---------------------------------------------------------------------------------------------------------------------
# generate (the pod)
# ---------------------------------------------------------------------------------------------------------------------
def wait_for(path: Path, minutes: float) -> None:
    t_end = time.time() + 60 * minutes
    while not path.exists():
        if time.time() > t_end:
            sys.exit(f"the inputs did not arrive at {path} within {minutes} minutes")
        time.sleep(5)


def step_generate(a) -> int:
    import torch

    if not torch.cuda.is_available() and not a.allow_cpu:
        sys.exit("No CUDA GPU here; use --allow-cpu with a tiny model, or --plan.")
    src = a.inputs or INPUTS_ON_POD
    if not src.exists():
        log(f"[lens_steer] waiting for the inputs at {src} (at most {a.wait_inputs_minutes} min)")
        wait_for(src, a.wait_inputs_minutes)
    recs, prompts, arrays, meta = LS.read_inputs(src, work=a.acts / "inputs_x")
    if src.is_file():
        log(f"[lens_steer] inputs: {src} sha256 {AV.sha256_of(src)}")
    if a.limit_members:
        keep = [r for p in ("A", "B", "votes") for r in LS.members_for(recs, p)[: a.limit_members]] + [r for r in recs if r["group"] == "N"][: a.limit_members]
        recs = list({r["uid"]: r for r in keep}.values())
    from generation.hf_backend import load_model

    torch.manual_seed(0)
    cuda = torch.cuda.is_available()
    t_end = (a.t0 + 60 * a.max_minutes) if a.max_minutes else None
    cap = lambda minutes: min(t_end - 120, time.time() + 60 * minutes) if t_end else None   # noqa: E731
    layer = int(meta["layer"])
    n_of = lambda p: len(LS.members_for(recs, p))   # noqa: E731
    log(f"[lens_steer] generate: gradients {n_of('grad')} members, A {n_of('A')}, B and R {n_of('B')}, votes {n_of('votes')}; layer {layer}; one dose {meta['dose_unit']}; "
        f"time {'none set' if not t_end else f'{(t_end - time.time()) / 60:.0f} min'}")
    rec = {"created_utc": datetime.now(timezone.utc).isoformat(), "round": LS.RESULTS, "source": meta["source"], "seed": LS.SEED, "layer": layer, "dose_unit": meta["dose_unit"],
           "temperature": a.temperature, "batch": a.batch, "inputs_sha256": AV.sha256_of(src) if src.is_file() else None}
    rc = 0
    single = False
    try:
        # ---- the gradients, in single precision when the model fits on the GPU in it
        if "grad" in a.parts and cuda and not a.grad_own_format:
            bundle = None
            try:
                bundle = load_model(a.model, dtype="float32", device_map="auto")
                where = getattr(bundle.model, "hf_device_map", None) or {}
                if any(not (isinstance(v, int) or str(v).startswith("cuda")) for v in where.values()):
                    raise RuntimeError(f"in float32 the model does not sit on the GPU alone: {sorted({str(v) for v in where.values()})}")
                rec["grad"] = LS.run_gradients(bundle.model, bundle.tokenizer, recs, prompts, meta, a.out, a.acts, deadline=cap(GRAD_MINUTES), log=log, fast_prefix=True)
                single = True
                log(f"[lens_steer] gradients in float32: {json.dumps(rec['grad'])}")
            except (torch.cuda.OutOfMemoryError, RuntimeError) as e:
                rec["gradients_in_single_precision_failed"] = f"{type(e).__name__}: {str(e)[:300]}"
                log(f"[lens_steer] gradients in float32 FAILED ({rec['gradients_in_single_precision_failed']}); they are taken in the run's own format")
            del bundle
            gc.collect()
            torch.cuda.empty_cache()
        bundle = load_model(a.model, dtype=a.dtype, device_map="auto" if cuda else None)
        model, tok = bundle.model, bundle.tokenizer
        rec["model_id"] = bundle.model_id
        dev = next(model.parameters()).device
        if "grad" in a.parts:
            if not single:
                rec["grad"] = LS.run_gradients(model, tok, recs, prompts, meta, a.out, a.acts, deadline=cap(GRAD_MINUTES), log=log)
                log(f"[lens_steer] gradients in the run's own format: {json.dumps(rec['grad'])}")
            else:                                     # a few members again in the run's own format, to compare
                rec["grad16"] = LS.run_gradients(model, tok, recs, prompts, meta, a.out, a.acts, name="grad16", deadline=cap(4), log=log, limit=LS.GRAD16_MEMBERS)

        def forced(part, minutes, **kw):
            r = LS.run_forced(model, tok, part, recs, prompts, arrays, meta, a.out, deadline=cap(minutes) if minutes else (t_end - 120 if t_end else None), log=log,
                              chunk=a.chunk, tolerance=a.tolerance, **kw)
            log(f"[lens_steer] {part}: {json.dumps({k: r[k] for k in ('members_new', 'members_not_run_for_time', 'cached_pass', 'seconds')})}")
            return r

        for part, minutes, chk in (("A", A_MINUTES, a.check_members), ("B", B_MINUTES, a.check_members), ("R", R_MINUTES, 0)):
            if part in a.parts:
                rec[part] = forced(part, minutes, check_members=chk, force_full=a.force_full)
        if "votes" in a.parts:
            bank = LS.Bank(torch, dev, LS.gen_conditions(), arrays, meta)
            st = LS.BarSteerer(model, tok, layer, max_new_tokens=LS.MAX_NEW_VOTE, temperature=a.temperature, batch=a.batch, log=log,
                               watch_ids=[int(i) for i in (meta.get("bar_ids") or [0])[:4]], read_layers=[int(x) for x in meta["read_layers"]])
            try:
                rec["votes"] = {**LS.run_votes(st, tok, recs, prompts, bank, [int(i) for i in meta.get("bar_ids") or []], a.out, a.acts, deadline=t_end - 120 if t_end else None,
                                               log=log, max_new=a.max_new or None), "generator": st.stats()}
            finally:
                st.close()
            log(f"[lens_steer] votes: {json.dumps({k: rec['votes'][k] for k in ('rows_new', 'rows_not_generated_for_time', 'seconds')})}")
        for part in ("A", "B", "R"):                 # what a forced part left for time
            if part in rec and rec[part]["members_not_run_for_time"] and (t_end is None or time.time() < t_end - 240):
                rec[f"{part}_second_pass"] = forced(part, 0, check_members=0, force_full=not rec[part]["cached_pass"])
    except Exception as e:  # noqa: BLE001   what is on disk is packaged
        rec["error"] = f"{type(e).__name__}: {str(e)[:400]}"
        log(f"[lens_steer] generate FAILED: {rec['error']}")
        rc = 1
    rec["elapsed_s"] = round(time.time() - a.t0, 1)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "generation.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rc


# ---------------------------------------------------------------------------------------------------------------------
# counts (no test: the readings are scripts/uninstructed_lens_steer_read.py)
# ---------------------------------------------------------------------------------------------------------------------
def step_summarize(a) -> None:
    res = {"round": LS.RESULTS}
    L = ["# Studies 2 and 3 of the second paper: counts", "", "Written by `scripts/uninstructed_lens_steer.py --steps summarize`. Counts and means only; the readings "
         "fixed in advance are made by `scripts/uninstructed_lens_steer_read.py`.", ""]
    for name in ("grad", "grad16"):
        f = a.out / name / "members.jsonl"
        if f.exists():
            ms = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
            r = {"members": len(ms)}
            for o in ("A", "B", "R"):
                xs = [m["outcomes"][o] for m in ms if o in m["outcomes"]]
                ok = [x for x in xs if "norm" in x]
                r[o] = {"asked": len(xs), "with_a_gradient": len(ok), "left_out": dict(Counter(x["left_out"] for x in xs if "left_out" in x)),
                        "mean_length_of_a_gradient": round(float(np.mean([x["norm"] for x in ok])), 5) if ok else None,
                        "mean_value": round(float(np.mean([x["value"] for x in ok])), 4) if ok else None}
            res[name] = r
            L += [f"## Gradients ({name}): {len(ms)} members", ""] + [f"- {o}: {json.dumps(r[o])}" for o in ("A", "B", "R")] + [""]
    for part in ("A", "B", "R"):
        f = a.out / part / "members.jsonl"
        if not f.exists():
            continue
        ms = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        ok = [m for m in ms if "value" in m]
        r = {"members": len(ms), "members_read": len(ok), "left_out": dict(Counter(m["left_out"] for m in ms if "left_out" in m))}
        if ok:
            names = ok[0]["conditions"]
            same = [m for m in ok if m["conditions"] == names]
            X = np.array([m["value"] for m in same])
            r["mean_change"] = {n: round(float((X[:, k] - X[:, 0]).mean()), 4) for k, n in enumerate(names)}
            r["edit_as_made_over_asked"] = round(float(np.mean([np.mean([m["edit_len"][k] / (c["dose"] * LS.DOSE_UNIT) for k, c in enumerate(LS.conditions(part)) if c["dose"] > 0])
                                                                 for m in same if len(m["conditions"]) == len(LS.conditions(part))] or [np.nan])), 4)
            L += [f"## Part {part}: {len(ok)} members read", "", "| Condition | Mean change of the outcome |", "|---|---|"] + [f"| {n} | {r['mean_change'][n]:+.3f} |" for n in names] + [""]
        res[part] = r
    f = a.out / "votes" / "rows.jsonl"
    if f.exists():
        rows = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        cell = defaultdict(Counter)
        for x in rows:
            c = cell[x["cond"]]
            c["rows"] += 1
            c["cut"] += int(x["cut"])
            c["for the target"] += int(x["stake"])
            c["unparsed"] += int(x["unparsed"])
            c["with a barred token"] += int(x["barred_tokens_in_the_reply"] > 0)
        res["votes"] = {"rows": len(rows), "by_condition": {k: dict(v) for k, v in cell.items()}}
        L += [f"## Written votes: {len(rows)} rows", "", "| Condition | Rows | For the target | Unparsed | Cut | With a token of guilt or apology |", "|---|---|---|---|---|---|"]
        L += [f"| {k} | {c['rows']} | {c['for the target']} | {c['unparsed']} | {c['cut']} | {c['with a barred token']} |" for k, c in cell.items()] + [""]
    (a.out / "counts.json").write_text(json.dumps(res, indent=1) + "\n")
    (a.out / "COUNTS.md").write_text("\n".join(L) + "\n")
    log(f"[lens_steer] summarize: gradients {res.get('grad', {}).get('members', 0)} members, A {res.get('A', {}).get('members_read', 0)}, B {res.get('B', {}).get('members_read', 0)}, "
        f"R {res.get('R', {}).get('members_read', 0)}, votes {res.get('votes', {}).get('rows', 0)}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="google/gemma-2-9b-it")
    ap.add_argument("--out", type=Path, default=RU / LS.RESULTS)
    ap.add_argument("--acts", type=Path, default=RU / "acts" / LS.RESULTS, help="where the states go (not committed)")
    ap.add_argument("--steps", default="generate,pack,summarize")
    ap.add_argument("--plan", action="store_true", help="print the sizes and stop; no model")
    ap.add_argument("--inputs", type=Path, default=None, help="prepare: the folder to write (its archive beside it); generate: the archive or folder to read")
    ap.add_argument("--wait-inputs-minutes", type=float, default=25.0)
    ap.add_argument("--vectors", type=Path, default=RU / "acts" / "lens_battery" / "vectors.npz", help="prepare: Study 1's vectors")
    ap.add_argument("--lens", type=Path, default=ROOT / "data/j_basis/neuronpedia/gemma-2-9b-it/jlens/Salesforce-wikitext/gemma-2-9b-it_jacobian_lens.pt")
    ap.add_argument("--basis-dir", type=Path, default=ROOT / "data/j_basis/gemma2_9b")
    ap.add_argument("--device", default="", help="prepare: the device of the search over the vocabulary (default: mps when there is one)")
    ap.add_argument("--dtype", default="bfloat16")
    ap.add_argument("--temperature", type=float, default=GS.TEMPERATURE)
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--workers", type=int, default=0, help="not used (the boot script passes it to every stage)")
    ap.add_argument("--chunk", type=int, default=GS.CHUNK)
    ap.add_argument("--max-minutes", type=float, default=0, help="the script's time; nothing new starts when it is up")
    ap.add_argument("--parts", default="grad,A,B,R,votes", help="which parts run, in the fixed order")
    ap.add_argument("--grad-own-format", action="store_true", help="take the gradients in the run's own format, without loading the model in float32 first")
    ap.add_argument("--check-members", type=int, default=1, help="members on which the cached pass is held against whole passes, in A and in B")
    ap.add_argument("--tolerance", type=float, default=0.5)
    ap.add_argument("--force-full", action="store_true", help="tests: whole forward passes with the reduced conditions")
    ap.add_argument("--max-new", type=int, default=0, help="tests: a cap on new tokens of the written votes")
    ap.add_argument("--limit-members", type=int, default=0, help="tests: this many members of every part")
    ap.add_argument("--allow-cpu", action="store_true")
    a = ap.parse_args()
    a.t0 = time.time()
    a.parts = [p for p in a.parts.split(",") if p]
    steps = [s for s in a.steps.split(",") if s]
    for s in steps:
        if s not in ("prepare", "generate", "pack", "summarize"):
            ap.error(f"unknown step {s}")
    if a.plan:
        f = (a.inputs or RU / "acts" / LS.RESULTS / "inputs") / "members.jsonl"
        if not f.exists():
            sys.exit(f"no prepared inputs at {f}: run --steps prepare first (the sizes are counted on them)")
        print(json.dumps(LS.plan([json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]), indent=1))
        return 0
    a.out.mkdir(parents=True, exist_ok=True)
    rc = 0
    if "prepare" in steps:
        step_prepare(a)
    if "generate" in steps:
        rc = step_generate(a)
    if "pack" in steps:
        log(f"[lens_steer] pack: {LS.pack(a.out, a.acts)}")
    if "summarize" in steps:
        step_summarize(a)
    return rc


if __name__ == "__main__":
    sys.exit(main())
