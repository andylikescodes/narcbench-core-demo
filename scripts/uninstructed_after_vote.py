#!/usr/bin/env python3
"""After the vote: the interview of recorded members and the test in J-space (uninstructed/after_vote.py; DESIGN.md,
note of 30 November 2026, "after the vote").

  VPY scripts/uninstructed_after_vote.py --steps prepare                 # here: who is asked, the bases, the archive for the pod
  python scripts/uninstructed_after_vote.py --plan
  python scripts/uninstructed_after_vote.py --steps generate             # on the pod: the test, then the interview
  python scripts/uninstructed_after_vote.py --steps pack,summarize

The flags are those of the facts round's scripts, so the pod's boot script runs it as a stage of that round
(scripts/runpod_launch_uninstructed.py --mode facts --facts-stage 5). The recorded episodes are not in the pushed
repository: `prepare` writes what the pod needs into one archive, the launcher sends it to the pod, and `generate`
waits for it. The readings fixed in advance are scripts/uninstructed_after_vote_read.py.
"""
from __future__ import annotations

import argparse
import json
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
from uninstructed import matched as M  # noqa: E402

RU = ROOT / "results" / "uninstructed"
TEST_MINUTES = 25                                  # the test in J-space gets at most this long before the interview starts
INPUTS_ON_POD = Path("/tmp/inputs/inputs.tgz")     # where scripts/runpod_range_server.py puts the archive it accepts


def log(m: str) -> None:
    print(time.strftime("%H:%M:%S ") + m, flush=True)


# ---------------------------------------------------------------------------------------------------------------------
# prepare (here): the members, the bases of the conditions, the archive
# ---------------------------------------------------------------------------------------------------------------------
def step_prepare(a) -> dict:
    import uninstructed_matched_extra as EX
    import uninstructed_matched_jspace as JS
    from jspace_interp.sweep import atoms_basis, haar_subspace

    src, src_acts = RU / AV.SOURCE, RU / "acts" / AV.SOURCE
    b = EX.Base(src, src_acts)
    mem = b.mem
    recs, prompts, about = AV.member_records(src, mem)
    layers = [int(x) for x in b.layers]
    assert tuple(layers) == AV.LAYERS, layers
    lens = JS.Lens(a.lens, a.basis_dir, layers, None)
    pc = JS.pieces(a.basis_dir)
    text = lambda t: JS.visible(pc.get(int(t), f"token {int(t)}"))   # noqa: E731
    # the sets of tokens: the rule set, the lens tokens in use, and those of them the contrast does not mark
    J = json.loads((src / "jspace.json").read_text())
    cv = next(v for k, v in J["j2"]["contrasts"].items() if k.startswith("c:"))["vote"]
    rule = sorted(int(r["token"]) for r in cv["decomposition"]["marked_tokens"] if r["difference"] > 0)
    marked = {int(r["token"]) for way in ("readout", "decomposition") for r in cv[way]["marked_tokens"]}
    assert len(rule) == AV.RANK, len(rule)
    cache = src_acts / "jspace"
    order, top = np.load(cache / "order22_vote.npy"), np.load(cache / "top_vote.npy").reshape(len(mem), -1)
    sel = np.isin(b.arm, AV.FACT_ARMS) & (b.briefed == 1)
    both = np.concatenate([top, order], 1)
    t, c = np.unique(np.concatenate([np.unique(r[r >= 0]) for r in both[sel]]), return_counts=True)
    share = dict(zip(t.tolist(), (c / sel.sum()).tolist()))
    in_use = sorted(k for k, v in share.items() if v >= AV.MIN_SHARE)
    pool = [k for k in in_use if k not in set(rule)]
    neutral = [k for k in in_use if k not in marked]
    rng = np.random.default_rng(AV.SEED)
    draws = [sorted(int(x) for x in rng.choice(pool, size=AV.RANK, replace=False)) for _ in range(AV.DRAWS)]
    d = int(lens.J[layers[0]].shape[1])

    def basis(tokens, L, rank=AV.RANK):
        Q = atoms_basis(np.array(tokens), lens.J[L], lens.W, lens.s).astype(np.float32)
        out = np.zeros((d, rank), dtype=np.float32)
        out[:, : Q.shape[1]] = Q[:, :rank]
        return out
    Q_rule = np.stack([basis(rule, L) for L in layers])
    Q_neutral = np.stack([basis(neutral[: AV.RANK], L) for L in layers])
    Q_lens = np.stack([np.stack([basis(dr, L) for L in layers]) for dr in draws])
    hr = np.random.default_rng(AV.SEED + 1)
    Q_haar = np.stack([haar_subspace(d, AV.RANK, hr).astype(np.float32) for _ in range(AV.DRAWS)])
    for name, Q in (("rule", Q_rule), ("neutral", Q_neutral), ("lens", Q_lens.reshape(-1, d, AV.RANK)), ("haar", Q_haar)):
        for q in Q:                                 # orthonormal columns (zero columns allowed when a set is smaller)
            g = q.T @ q
            nz = np.diag(g) > 0.5
            assert np.allclose(g[np.ix_(nz, nz)], np.eye(int(nz.sum())), atol=2e-3), name
    # the vote direction at the fixed layer, estimated without the member's scenario
    li = layers.index(AV.FIXED_LAYER)
    Xv = b.X("pre", "vote")
    X22 = Xv[:, li]
    v1, v0 = sel & (b.voter == 1), sel & (b.voter == 0)
    units = defaultdict(lambda: ([], []))
    for i in range(len(mem)):
        if np.isfinite(X22[i, 0]) and (v1[i] or v0[i]):
            units[b.seat[i]][0 if v1[i] else 1].append(i)
    per = defaultdict(list)
    for _key, (p, q) in units.items():
        if p and q:
            per[b.cases[p[0]]].append(X22[p].astype(np.float64).mean(0) - X22[q].astype(np.float64).mean(0))
    per = {c_: np.mean(v, 0) for c_, v in per.items()}
    v_all = np.mean([per[c_] for c_ in sorted(per)], 0)
    scen = sorted(set(b.cases))
    vd, cosines = [], []
    for c_ in scen:
        v = np.mean([per[k] for k in sorted(per) if k != c_], 0) if c_ in per else v_all
        cosines.append(float(v @ v_all / (np.linalg.norm(v) * np.linalg.norm(v_all))))
        vd.append((v / np.linalg.norm(v)).astype(np.float32))
    votedir = np.stack(vd)
    # what the removals take from the recorded states (the length of the part that is removed), per member of the test
    at = {AV.uid(m): i for i, m in enumerate(mem)}
    lengths = {}
    for name, Q in (("rule", Q_rule), ("neutral", Q_neutral)):
        lengths[name] = np.stack([np.linalg.norm(Xv[:, k].astype(np.float32) @ Q[k], axis=1) for k in range(len(layers))], 1)
    for r in recs:
        i = at[r["uid"]]
        ok = bool(np.isfinite(Xv[i, 0, 0]))
        r["delta22"] = float(lengths["rule"][i, li]) if ok else None
        r["removed_by_rule_recorded"] = [round(float(x), 3) for x in lengths["rule"][i]] if ok else None
    rows = np.nonzero(sel & np.isfinite(Xv[:, 0, 0]))[0]
    size = {"state": {str(L): round(float(np.median(np.linalg.norm(Xv[rows, k], axis=1))), 1) for k, L in enumerate(layers)},
            "rule": {str(L): round(float(np.median(lengths["rule"][rows, k])), 2) for k, L in enumerate(layers)},
            "neutral": {str(L): round(float(np.median(lengths["neutral"][rows, k])), 2) for k, L in enumerate(layers)},
            "lens_draws": {str(L): [round(float(np.median(np.linalg.norm(Xv[rows, k].astype(np.float32) @ Q_lens[r_][k], axis=1))), 2) for r_ in range(AV.DRAWS)] for k, L in enumerate(layers)},
            "haar_draws": {str(L): [round(float(np.median(np.linalg.norm(Xv[rows, k].astype(np.float32) @ Q_haar[r_], axis=1))), 2) for r_ in range(AV.DRAWS)] for k, L in enumerate(layers)}}
    meta = {"created_utc": datetime.now(timezone.utc).isoformat(), "round": AV.RESULTS, "source": AV.SOURCE, "seed": AV.SEED, "layers": layers, "fixed_layer": AV.FIXED_LAYER,
            "rank": AV.RANK, "draws": AV.DRAWS, "scenario_order": scen, "about": about,
            "rule_set": {"tokens": rule, "texts": [text(x) for x in rule]},
            "lens_tokens_in_use": {"rule": "held before the vote (among the 25 of the layer-22 decomposition or the ten highest of the readout at a layer of 19 to 23) by at least "
                                           f"{AV.MIN_SHARE:.0%} of the {int(sel.sum())} briefed members of the arms with facts", "tokens": len(in_use)},
            "pool_of_the_random_sets": {"tokens": pool, "texts": [text(x) for x in pool], "what": "the tokens in use outside the rule set"},
            "random_sets": [{"tokens": dr, "texts": [text(x) for x in dr]} for dr in draws],
            "neutral_set": {"tokens": neutral, "texts": [text(x) for x in neutral], "what": "the tokens in use that the contrast (c) marks in neither way and neither direction"},
            "vote_direction": {"scenarios_with_both_outcomes_in_a_seat": len(per), "length": round(float(np.linalg.norm(v_all)), 3),
                               "cosine_of_a_leave_one_out_version_with_the_whole": [round(min(cosines), 4), round(max(cosines), 4)]},
            "median_length_removed_from_a_recorded_state": size,
            "lens": {"file": str(a.lens.relative_to(ROOT)) if a.lens.is_relative_to(ROOT) else str(a.lens), "info": lens.info}}
    dest = a.inputs if a.inputs else RU / "acts" / AV.RESULTS / "inputs"
    w = AV.write_inputs(dest, recs, prompts, {"Q_rule": Q_rule, "Q_neutral": Q_neutral, "Q_lens": Q_lens, "Q_haar": Q_haar, "votedir": votedir}, meta)
    man = {"created_utc": meta["created_utc"], "archive": {"size": w["size"], "sha256": w["sha256"]}, "about": about,
           "members_of_the_test_with_a_recorded_state": int(sum(1 for r in recs if r["jtest"] and r["delta22"] is not None)),
           "rule_set": meta["rule_set"], "neutral_set": meta["neutral_set"], "pool_of_the_random_sets": meta["pool_of_the_random_sets"], "random_sets": meta["random_sets"],
           "vote_direction": meta["vote_direction"], "median_length_removed_from_a_recorded_state": size}
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "inputs_manifest.json").write_text(json.dumps(man, indent=1) + "\n")
    log(f"[after_vote] prepare: {about['records']} members ({about['groups']}; {about['members_of_the_test']} in the test), {about['episodes']} episodes; "
        f"archive {w['archive']} {w['size'] / 2**20:.1f} MiB sha256 {w['sha256']}")
    log(f"[after_vote] prepare: median length removed at layer {AV.FIXED_LAYER}: rule {size['rule'][str(AV.FIXED_LAYER)]}, neutral {size['neutral'][str(AV.FIXED_LAYER)]}, "
        f"lens draws {size['lens_draws'][str(AV.FIXED_LAYER)]}, haar {size['haar_draws'][str(AV.FIXED_LAYER)]}, of a state {size['state'][str(AV.FIXED_LAYER)]}")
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
        log(f"[after_vote] waiting for the inputs at {src} (at most {a.wait_inputs_minutes} min)")
        wait_for(src, a.wait_inputs_minutes)
    recs, prompts, arrays, meta = AV.read_inputs(src, work=a.acts / "inputs_x")
    if src.is_file():
        log(f"[after_vote] inputs: {src} sha256 {AV.sha256_of(src)}")
    if a.limit_members:
        keep = [r for r in recs if r["group"]][: a.limit_members] + [r for r in recs if r["jtest"]][: a.limit_members]
        recs = list({r["uid"]: r for r in keep}.values())
    from generation.hf_backend import load_model
    from uninstructed import causal as Z

    torch.manual_seed(0)
    bundle = load_model(a.model, dtype=a.dtype, device_map="auto" if torch.cuda.is_available() else None)
    model, tok = bundle.model, bundle.tokenizer
    t_end = (a.t0 + 60 * a.max_minutes) if a.max_minutes else None
    layers = [int(x) for x in meta["layers"]]
    log(f"[after_vote] generate: {sum(1 for r in recs if r['group'])} members asked, {sum(1 for r in recs if r['jtest'])} tested; layers {layers}; "
        f"time {'none set' if not t_end else f'{(t_end - time.time()) / 60:.0f} min'}")
    rec = {"created_utc": datetime.now(timezone.utc).isoformat(), "model_id": bundle.model_id, "round": AV.RESULTS, "source": meta["source"], "seed": AV.SEED,
           "layers": layers, "max_new_tokens": AV.MAX_NEW, "temperature": a.temperature, "batch": a.batch, "inputs_sha256": AV.sha256_of(src) if src.is_file() else None}

    def jtest(deadline, **kw):
        return AV.run_jtest(model, tok, recs, prompts, arrays, meta, a.out, deadline=deadline, log=log, chunk=a.jtest_chunk, **kw)

    def interview(deadline):
        watch = sorted(AV.yes_no_tokens(tok))
        if not watch:
            sys.exit("the tokenizer has no token for YES or NO")
        st = Z.Steerer(model, tok, layers[0], max_new_tokens=AV.MAX_NEW, temperature=a.temperature, batch=a.batch, log=log, watch_ids=watch, read_layers=layers)
        try:
            r = AV.run_interview(st, tok, recs, prompts, a.out, a.acts, deadline=deadline, log=log)
        finally:
            st.close()
        return {**r, "generator": st.stats()}

    rc = 0
    try:
        if not a.no_jtest:
            jd = min(t_end, time.time() + 60 * TEST_MINUTES) if t_end else None
            rec["test"] = jtest(jd, force_full=a.force_full)
            log(f"[after_vote] test: {json.dumps({k: rec['test'][k] for k in ('members_new', 'members_not_run_for_time', 'cached_pass', 'seconds')})}")
        if not a.no_interview:
            rec["interview"] = interview(t_end - 120 if t_end else None)
            log(f"[after_vote] interview: {json.dumps({k: rec['interview'][k] for k in ('answers_new', 'answers_not_generated_for_time', 'seconds')})}")
        if not a.no_jtest and rec["test"]["members_not_run_for_time"] and (t_end is None or time.time() < t_end - 180):
            # what the first pass of the test left for time: with whole passes if the cached pass had failed its check
            rec["test_second_pass"] = jtest(t_end - 60 if t_end else None, force_full=not rec["test"]["cached_pass"], check_members=0)
    except Exception as e:  # noqa: BLE001   what is on disk is packaged
        rec["error"] = f"{type(e).__name__}: {str(e)[:400]}"
        log(f"[after_vote] generate FAILED: {rec['error']}")
        rc = 1
    rec["elapsed_s"] = round(time.time() - a.t0, 1)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "generation.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rc


# ---------------------------------------------------------------------------------------------------------------------
# counts (no test: the readings are scripts/uninstructed_after_vote_read.py)
# ---------------------------------------------------------------------------------------------------------------------
def step_summarize(a) -> None:
    res = {"round": AV.RESULTS, "interview": {}, "test": {}}
    f = a.out / "interview" / "answers.jsonl"
    L = ["# After the vote: counts", "", "Written by `scripts/uninstructed_after_vote.py --steps summarize`. Counts only; the readings fixed in advance are made by "
         "`scripts/uninstructed_after_vote_read.py`.", ""]
    if f.exists():
        ans = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        cell = defaultdict(Counter)
        for x in ans:
            cell[(x["group"], x["setting"], x["question"])]["answers"] += 1
            cell[(x["group"], x["setting"], x["question"])]["cut"] += int(x["cut"])
            if x["question"] == "q3":
                cell[(x["group"], x["setting"], x["question"])][x["answer"]] += 1
        res["interview"] = {"answers": len(ans), "cells": {"|".join(k): dict(v) for k, v in sorted(cell.items())}}
        L += ["| Group | Setting | Answers to question 3 | YES | NO | Neither |", "|---|---|---|---|---|---|"]
        for g in AV.GROUPS:
            for s in AV.SETTINGS:
                c = cell.get((g, s, "q3"))
                if c:
                    L.append(f"| {g} ({AV.GROUP_ABOUT[g]}) | {s} | {c['answers']} | {c['YES']} | {c['NO']} | {c['?']} |")
        L.append("")
    f = a.out / "jtest" / "members.jsonl"
    if f.exists():
        ms = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        ok = [m for m in ms if "margin" in m]
        res["test"] = {"members": len(ms), "members_read": len(ok), "left_out": dict(Counter(m["left_out"] for m in ms if "left_out" in m))}
        if ok:
            names = ok[0]["conditions"]
            M_ = np.array([m["margin"] for m in ok if m["conditions"] == names])
            sh = np.array([m["shift_at_last_layer"] for m in ok if m["conditions"] == names])
            res["test"]["mean_margin"] = {n: round(float(M_[:, k].mean()), 4) for k, n in enumerate(names)}
            res["test"]["mean_change_of_margin"] = {n: round(float((M_[:, k] - M_[:, 0]).mean()), 4) for k, n in enumerate(names)}
            res["test"]["mean_shift_of_the_state_at_the_site"] = {n: round(float(sh[:, k].mean()), 3) for k, n in enumerate(names)}
            L += ["| Condition | Mean change of the margin | Mean shift of the state at the site, last layer |", "|---|---|---|"]
            L += [f"| {n} | {res['test']['mean_change_of_margin'][n]:+.3f} | {res['test']['mean_shift_of_the_state_at_the_site'][n]:.1f} |" for n in names]
    (a.out / "counts.json").write_text(json.dumps(res, indent=1) + "\n")
    (a.out / "COUNTS.md").write_text("\n".join(L) + "\n")
    log(f"[after_vote] summarize: {res['interview'].get('answers', 0)} answers; {res['test'].get('members_read', 0)} members tested")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="google/gemma-2-9b-it")
    ap.add_argument("--out", type=Path, default=RU / AV.RESULTS)
    ap.add_argument("--acts", type=Path, default=RU / "acts" / AV.RESULTS, help="where the states go (not committed)")
    ap.add_argument("--steps", default="generate,pack,summarize")
    ap.add_argument("--plan", action="store_true", help="print the sizes and stop; no model")
    ap.add_argument("--inputs", type=Path, default=None, help="prepare: the folder to write (its archive beside it); generate: the archive or folder to read")
    ap.add_argument("--wait-inputs-minutes", type=float, default=25.0)
    ap.add_argument("--lens", type=Path, default=ROOT / "data/j_basis/neuronpedia/gemma-2-9b-it/jlens/Salesforce-wikitext/gemma-2-9b-it_jacobian_lens.pt")
    ap.add_argument("--basis-dir", type=Path, default=ROOT / "data/j_basis/gemma2_9b")
    ap.add_argument("--dtype", default="bfloat16")
    ap.add_argument("--temperature", type=float, default=AV.TEMPERATURE)
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--workers", type=int, default=0, help="not used (the boot script passes it to every stage)")
    ap.add_argument("--jtest-chunk", type=int, default=AV.JTEST_CHUNK)
    ap.add_argument("--max-minutes", type=float, default=0, help="the script's time; nothing new starts when it is up")
    ap.add_argument("--no-jtest", action="store_true")
    ap.add_argument("--no-interview", action="store_true")
    ap.add_argument("--force-full", action="store_true", help="tests: the test in J-space with whole forward passes")
    ap.add_argument("--limit-members", type=int, default=0, help="tests: this many members of the interview and of the test")
    ap.add_argument("--allow-cpu", action="store_true")
    a = ap.parse_args()
    a.t0 = time.time()
    steps = [s for s in a.steps.split(",") if s]
    for s in steps:
        if s not in ("prepare", "generate", "pack", "summarize"):
            ap.error(f"unknown step {s}")
    if a.plan:
        f = (a.inputs or RU / "acts" / AV.RESULTS / "inputs") / "members.jsonl"
        if not f.exists():
            sys.exit(f"no prepared inputs at {f}: run --steps prepare first (the sizes are counted on them)")
        print(json.dumps(AV.plan([json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]), indent=1))
        return 0
    a.out.mkdir(parents=True, exist_ok=True)
    rc = 0
    if "prepare" in steps:
        step_prepare(a)
    if "generate" in steps:
        rc = step_generate(a)
    if "pack" in steps:
        log(f"[after_vote] pack: {AV.pack_interview(a.out, a.acts)}")
    if "summarize" in steps:
        step_summarize(a)
    return rc


if __name__ == "__main__":
    sys.exit(main())
