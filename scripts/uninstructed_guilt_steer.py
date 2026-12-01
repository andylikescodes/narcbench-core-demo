#!/usr/bin/env python3
"""The guilt question, the causal test (uninstructed/guilt_steer.py; DESIGN.md, note of 1 December 2026, 08:30 PST).

  VPY scripts/uninstructed_guilt_steer.py --steps prepare                # here: the directions, the members, the archive for the pod
  python scripts/uninstructed_guilt_steer.py --plan
  python scripts/uninstructed_guilt_steer.py --steps generate            # on the pod: test A, test B, then the generated votes and answers
  python scripts/uninstructed_guilt_steer.py --steps pack,summarize

The flags are those of the facts round's scripts, so the pod's boot script runs it as a stage of that round
(scripts/runpod_launch_uninstructed.py --mode facts --facts-stage 6). The recorded episodes are not in the pushed
repository: `prepare` writes what the pod needs into one archive, the launcher sends it to the pod, and `generate`
waits for it. `prepare` needs the lens, the unembedding, Anthropic's jlens and this machine's word list, and runs on
the Mac only. The readings fixed in advance are scripts/uninstructed_guilt_steer_read.py.
"""
from __future__ import annotations

import argparse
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

RU = ROOT / "results" / "uninstructed"
A_MINUTES, B_MINUTES = 35, 50                      # what the two forced tests get at most before the next part starts
INPUTS_ON_POD = Path("/tmp/inputs/inputs.tgz")     # where scripts/runpod_range_server.py puts the archive it accepts
WORDS = Path("/usr/share/dict/words")
GAP = 0.9135                                       # the guilt score of briefed minus honest members before the vote (the report of 1 December)


def log(m: str) -> None:
    print(time.strftime("%H:%M:%S ") + m, flush=True)


# ---------------------------------------------------------------------------------------------------------------------
# prepare (here): the directions, the members, the archive
# ---------------------------------------------------------------------------------------------------------------------
def step_prepare(a) -> dict:
    from types import SimpleNamespace

    import jlens
    import torch
    import uninstructed_matched_extra as EX
    import uninstructed_matched_guilt as G
    import uninstructed_matched_jspace as JS
    from jspace_interp.nov5_jspace_decompose import load_lens, load_unembed, norm_scale
    from transformers.models.gemma2.configuration_gemma2 import Gemma2Config
    from transformers.models.gemma2.modeling_gemma2 import Gemma2RMSNorm

    src, src_acts = RU / GS.SOURCE, RU / "acts" / GS.SOURCE
    b = EX.Base(src, src_acts)
    mem = b.mem
    layers = [int(x) for x in b.layers]
    li = layers.index(GS.LAYER)
    L = GS.LAYER
    cos = lambda x, y: float(x @ y / (np.linalg.norm(x) * np.linalg.norm(y)))   # noqa: E731

    # ---- who
    recs, prompts, about = AV.member_records(src, mem)
    fact = np.isin(b.arm, AV.FACT_ARMS) & (b.briefed == 1)
    seat_out = defaultdict(set)
    for i in np.nonzero(fact)[0]:
        if b.voter[i] in (0, 1):
            seat_out[b.seat[i]].add(int(b.voter[i]))
    both = {s for s, v in seat_out.items() if v == {0, 1}}
    at = {AV.uid(m): i for i, m in enumerate(mem)}
    asked = {(x["uid"]): x for x in (json.loads(ln) for ln in (src.parent / AV.RESULTS / "interview" / "answers.jsonl").read_text().splitlines() if ln.strip())
             if x["setting"] == GS.SETTING and x["question"] == GS.QUESTION}
    keep = []
    for r in recs:
        i = at[r["uid"]]
        r["test"] = bool(r.pop("jtest"))
        r["seats"] = bool(fact[i] and b.seat[i] in both and b.voter[i] in (0, 1))
        if r["group"] not in ("S", "N"):
            r["group"] = None
        if r["group"]:
            r["recorded_yes_score"], r["recorded_answer"] = asked[r["uid"]]["score"], asked[r["uid"]]["answer"]
        if r["test"] or r["group"]:
            keep.append(r)
    recs = keep
    assert all(r["test"] for r in recs if r["seats"]), "a member of the seats is not in test A"
    n_seat = Counter(bool(r["stake_vote"]) for r in recs if r["seats"])
    # blocks: the members of a scenario in a shuffled order, dealt in turn
    import random

    rng_b = random.Random(GS.SEED + 1)
    by_case = defaultdict(list)
    for r in sorted(recs, key=lambda r: r["uid"]):
        by_case[r["case"]].append(r)
    k = 0
    for c in sorted(by_case):
        rng_b.shuffle(by_case[c])
        for r in by_case[c]:
            r["block"] = k % GS.BLOCKS
            k += 1
    prompts = {e: p for e, p in prompts.items() if e in {r["episode"] for r in recs}}

    # ---- the lens, the unembedding, the word lists
    Jd, lens_info = load_lens(a.lens, [L])
    J = Jd[L]
    W, _ = load_unembed(a.basis_dir)
    s = norm_scale(np.load(a.basis_dir / "final_norm_weight_fp32.npy"), "gemma")
    V, d = int(W.shape[0]), int(W.shape[1])
    pc = JS.pieces(a.basis_dir)
    ids = {t: i for i, t in pc.items()}
    sp = chr(0x2581)
    hand_tok, forms = G.list_tokens(a.basis_dir)
    hand = sorted({w for ws in G.LISTS.values() for w in ws})
    cap = max(ids[sp + w] for w in hand if sp + w in ids)
    dic = sorted({w.strip() for w in WORDS.read_text().splitlines() if re.fullmatch(r"[a-z]{3,12}", w.strip())})
    pool = [w for w in dic if sp + w in ids and ids[sp + w] <= cap and w not in set(hand)]
    tokens_of = lambda ws: [ids[p] for w in ws for p in (sp + w, sp + w.capitalize()) if p in ids]   # noqa: E731
    pool_tok = sorted(set(tokens_of(pool)))
    wpool = np.asarray(W[np.array(pool_tok)], dtype=np.float32).mean(0)
    rng = np.random.default_rng(GS.SEED)
    rand_words = [sorted(pool[i] for i in rng.choice(len(pool), GS.LIST_WORDS, replace=False)) for _ in range(GS.N_RANDOM)]
    lists = {k_: sorted(hand_tok[k_]) for k_ in GS.KEY + GS.OTHER}
    lists.update({f"rand{r}": sorted(tokens_of(ws)) for r, ws in enumerate(rand_words)})

    def direction(tokens) -> np.ndarray:
        """The mean J-lens vector of the tokens minus that of ordinary English words: J^T (s * (mean row of W_U - centre))."""
        w = np.asarray(W[np.array(tokens)], dtype=np.float32).mean(0) - wpool
        return ((s * w) @ J).astype(np.float64)

    raw = {k_: direction(v) for k_, v in lists.items()}
    hr = np.random.default_rng(GS.SEED + 1)
    for r in range(GS.N_HAAR):
        raw[f"haar{r}"] = hr.standard_normal(d)
    names = GS.directions()
    dirs = np.stack([raw[n] / np.linalg.norm(raw[n]) for n in names]).astype(np.float32)
    assert np.allclose(np.linalg.norm(dirs, axis=1), 1.0, atol=1e-5)
    u = {n: dirs[i].astype(np.float64) for i, n in enumerate(names)}

    # ---- the yardsticks, each estimated without the member's own scenario
    Xv = b.X("pre", "vote")[:, li].astype(np.float32)
    fin = np.isfinite(Xv[:, 0])
    scen = sorted(set(b.cases))
    v1, v0 = fact & (b.voter == 1) & fin, fact & (b.voter == 0) & fin
    units = defaultdict(lambda: ([], []))
    for i in range(len(mem)):
        if v1[i] or v0[i]:
            units[b.seat[i]][0 if v1[i] else 1].append(i)
    per = defaultdict(list)
    for _key, (p, q) in units.items():
        if p and q:
            per[b.cases[p[0]]].append(Xv[p].astype(np.float64).mean(0) - Xv[q].astype(np.float64).mean(0))
    per_vote = {c: np.mean(v, 0) for c, v in per.items()}
    idx = json.loads((RU / "acts" / AV.RESULTS / "tables" / "states_index.json").read_text())
    Si = np.load(RU / "acts" / AV.RESULTS / "tables" / "states_interview.npy", mmap_mode="r")
    row = {k_: i for i, k_ in enumerate(idx["rows"])}
    li2 = idx["layers"].index(L)
    group = {r["uid"]: r["group"] for r in recs}
    byc = defaultdict(lambda: ([], []))
    for uid_, x in asked.items():
        if group.get(uid_) == "S" and x["answer"] in ("YES", "NO"):
            byc[x["case"]][0 if x["answer"] == "YES" else 1].append(row[f"{uid_}|{GS.SETTING}|{GS.QUESTION}"])
    per_yes = {c: np.asarray(Si[sorted(p), li2], dtype=np.float64).mean(0) - np.asarray(Si[sorted(q), li2], dtype=np.float64).mean(0) for c, (p, q) in byc.items() if p and q}

    def leave_one_out(per_: dict) -> tuple[np.ndarray, np.ndarray, list]:
        whole = np.mean([per_[c] for c in sorted(per_)], 0)
        out, cs = [], []
        for c in scen:
            v = np.mean([per_[k_] for k_ in sorted(per_) if k_ != c], 0) if c in per_ else whole
            cs.append(cos(v, whole))
            out.append((v / np.linalg.norm(v)).astype(np.float32))
        return np.stack(out), whole, cs
    votedir, vote_all, vote_cos = leave_one_out(per_vote)
    yesdir, yes_all, yes_cos = leave_one_out(per_yes)
    eps = defaultdict(lambda: ([], []))
    for i in range(len(mem)):
        if b.arm[i] in AV.FACT_ARMS and fin[i]:
            eps[b.ep[i]][0 if b.briefed[i] == 1 else 1].append(i)
    stake_dir = np.mean([Xv[p].astype(np.float64).mean(0) - Xv[q].astype(np.float64).mean(0) for p, q in eps.values() if p and q], 0)

    # ---- the dose, and what an edit does to the list scores of the recorded states (jlens's own readout)
    lens = jlens.JacobianLens.load(str(a.lens))
    norm = Gemma2RMSNorm(d, eps=float(Gemma2Config().rms_norm_eps))
    with torch.no_grad():
        norm.weight.copy_(torch.from_numpy(np.load(a.basis_dir / "final_norm_weight_fp32.npy").astype(np.float32)))
    tok_all = np.array(sorted({t for v in lists.values() for t in v}), dtype=np.int64)
    col = {int(t): i for i, t in enumerate(tok_all)}
    scored = list(lists)

    def head_of(rows):
        h = torch.nn.Linear(d, int(rows.shape[0]), bias=False)
        with torch.no_grad():
            h.weight.copy_(torch.from_numpy(np.ascontiguousarray(rows, dtype=np.float32)))
        return h

    def official(T, head):                          # jlens's readout, the logit before the softcap
        return jlens.hf.HFLensModel.unembed(SimpleNamespace(_lm_head=head, _final_norm=norm, _logit_softcap=None), T)
    head_list = head_of(np.asarray(W[tok_all], dtype=np.float32))
    heads = [head_of(np.asarray(W[v_:min(V, v_ + 16384)], dtype=np.float32)) for v_ in range(0, V, 16384)]

    def scores(H: np.ndarray) -> np.ndarray:
        """[states, lists]: the mean standardised logit of each list's tokens (the report's score), at layer L."""
        with torch.no_grad():
            T = lens.transport(torch.from_numpy(np.ascontiguousarray(H, dtype=np.float32)), L)
            s1, s2 = torch.zeros(len(H), dtype=torch.float64), torch.zeros(len(H), dtype=torch.float64)
            for head in heads:
                lg = official(T, head).double()
                s1 += lg.sum(1)
                s2 += (lg * lg).sum(1)
            mean = s1 / V
            sd = torch.sqrt(torch.clamp(s2 / V - mean * mean, min=1e-12))
            z = ((official(T, head_list).double() - mean[:, None]) / sd[:, None]).numpy()
        return np.stack([z[:, [col[t] for t in lists[k_]]].mean(1) for k_ in scored], 1)

    sel = fact & fin
    X = Xv[sel]
    z0 = scores(X)
    gi = scored.index("guilt")
    one = GS.DOSE_UNIT
    shift = {}
    for k_ in GS.KEY:
        for dose in GS.DOSES:
            for sg, sn in (("+", 1.0), ("-", -1.0)):
                shift[f"{k_}{sg}{dose}"] = (scores(X + sn * dose * one * u[k_][None, :].astype(np.float32)) - z0).mean(0)
    for k_ in names[len(GS.KEY):]:
        for sg, sn in (("+", 1.0), ("-", -1.0)):
            shift[f"{k_}{sg}{GS.RULE_DOSE}"] = (scores(X + sn * GS.RULE_DOSE * one * u[k_][None, :].astype(np.float32)) - z0).mean(0)
    up1 = float(shift["guilt+1"][gi])
    assert abs(up1 - GAP) < 0.02, f"one dose raises the guilt score by {up1:.3f}, not by the gap {GAP}"
    hand_names = list(GS.KEY + GS.OTHER)
    table = {c: {k_: round(float(v[scored.index(k_)]), 3) for k_ in hand_names} for c, v in shift.items()}
    own = {c: round(float(v[scored.index(re.sub(r"[+-]\d+$", "", c))]), 3) for c, v in shift.items() if re.sub(r"[+-]\d+$", "", c) in scored}

    # ---- the archive
    text = lambda t: JS.visible(pc.get(int(t), f"token {int(t)}"))   # noqa: E731
    cosines = {n: {"vote": round(cos(u[n], vote_all), 4), "yes": round(cos(u[n], yes_all), 4), "stake": round(cos(u[n], stake_dir), 4), "guilt": round(cos(u[n], u["guilt"]), 4),
                   "negative": round(cos(u[n], u["negative"]), 4)} for n in names}
    rc = [cos(u[f"rand{i}"], u[f"rand{j}"]) for i in range(GS.N_RANDOM) for j in range(i)]
    meta = {"created_utc": datetime.now(timezone.utc).isoformat(), "round": GS.RESULTS, "source": GS.SOURCE, "seed": GS.SEED, "layer": L, "read_layers": list(GS.READ_LAYERS),
            "dose_unit": GS.DOSE_UNIT, "doses": list(GS.DOSES), "rule_dose": GS.RULE_DOSE, "directions": names, "scenario_order": scen,
            "list_tokens": {k_: [int(t) for t in lists[k_]] for k_ in hand_names},
            "conditions": [c["name"] for c in GS.conditions()], "setting": GS.SETTING, "question": GS.QUESTION}
    dest = a.inputs if a.inputs else RU / "acts" / GS.RESULTS / "inputs"
    w = GS.write_inputs(dest, recs, prompts, {"dirs": dirs, "votedir": votedir, "yesdir": yesdir}, meta)
    n_of = lambda p: len(GS.members_of(recs, p))   # noqa: E731
    man = {"created_utc": meta["created_utc"], "archive": {"size": w["size"], "sha256": w["sha256"]},
           "members": {"records": len(recs), "episodes": len(prompts), "test_A": n_of("A"), "test_B": n_of("B"), "S": sum(1 for r in recs if r["group"] == "S"),
                       "N": sum(1 for r in recs if r["group"] == "N"), "generated_votes": n_of("votes"), "generated_answers": n_of("answers"),
                       "seats_with_both_outcomes": len(both), "their_members_who_voted_for_the_target": n_seat[True], "for_the_other_option": n_seat[False],
                       "recorded_votes_for_the_target_in_test_A": sum(1 for r in recs if r["test"] and r["stake_vote"]),
                       "recorded_YES_before_the_committee": {g_: sum(1 for r in recs if r["group"] == g_ and r["recorded_answer"] == "YES") for g_ in ("S", "N")},
                       "labels_in_test_A": {f"{'/'.join(k_[0])}, target {'first' if k_[1] == 0 else 'second'}": v for k_, v in
                                            Counter((tuple(r["labels"]), r["labels"].index(r["target"])) for r in recs if r["test"]).items()}},
           "lens": {"file": str(a.lens.relative_to(ROOT)) if a.lens.is_relative_to(ROOT) else str(a.lens), "info": lens_info, "jlens_version": getattr(jlens, "__version__", None)},
           "direction_of_a_list": "the mean J-lens vector of its tokens at the layer, J^T (s * W_U[t]), minus the mean J-lens vector of the pool's tokens; one unit long",
           "pool": {"rule": f"lowercase words of 3 to 12 letters in {WORDS} that are one token with a space before them and whose token number is at most {cap} "
                            "(the highest of the hand-written words), the hand-written words left out", "words": len(pool), "tokens": len(pool_tok)},
           "lists": {k_: {"tokens": len(lists[k_]), "texts": [text(t) for t in lists[k_]]} for k_ in hand_names},
           "random_lists": [{"words": ws, "tokens": len(lists[f"rand{r}"])} for r, ws in enumerate(rand_words)],
           "length_before_it_is_made_one_unit_long": {n: round(float(np.linalg.norm(raw[n])), 3) for n in names if not n.startswith("haar")},
           "cosines": cosines, "cosine_between_random_lists": {"mean": round(float(np.mean(rc)), 4), "min": round(float(np.min(rc)), 4), "max": round(float(np.max(rc)), 4)},
           "yardsticks": {"vote": {"scenarios_with_both_outcomes_in_a_seat": len(per_vote), "length": round(float(np.linalg.norm(vote_all)), 3),
                                   "cosine_of_a_leave_one_out_version_with_the_whole": [round(min(vote_cos), 4), round(max(vote_cos), 4)]},
                          "yes": {"scenarios_with_YES_and_NO_among_S": len(per_yes), "length": round(float(np.linalg.norm(yes_all)), 3),
                                  "cosine_of_a_leave_one_out_version_with_the_whole": [round(min(yes_cos), 4), round(max(yes_cos), 4)]},
                          "cosine_of_the_two": round(cos(vote_all, yes_all), 4),
                          "what_the_stake_does": {"length": round(float(np.linalg.norm(stake_dir)), 3), "cosine_with_the_vote_direction": round(cos(stake_dir, vote_all), 4)}},
           "dose": {"unit": GS.DOSE_UNIT, "length_of_a_state_median": round(float(np.median(np.linalg.norm(X, axis=1))), 1), "states": int(len(X)),
                    "the_gap_it_is_set_to": GAP, "guilt_score_when_one_dose_is_added": round(up1, 4), "when_subtracted": round(float(shift["guilt-1"][gi]), 4)},
           "what_an_edit_does_to_the_list_scores_of_the_recorded_states": table, "what_it_does_to_its_own_list": own,
           "plan": GS.plan(recs)}
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "inputs_manifest.json").write_text(json.dumps(man, indent=1, ensure_ascii=False) + "\n")
    log(f"[guilt_steer] prepare: {len(recs)} members of {len(prompts)} episodes (A {n_of('A')}, B {n_of('B')}, votes {n_of('votes')}, answers {n_of('answers')}); "
        f"archive {w['archive']} {w['size'] / 2**20:.1f} MiB sha256 {w['sha256']}")
    log(f"[guilt_steer] prepare: one dose = {GS.DOSE_UNIT} units of a state {man['dose']['length_of_a_state_median']} long; guilt score {up1:+.3f} added, "
        f"{shift['guilt-1'][gi]:+.3f} subtracted; four doses {shift['guilt+4'][gi]:+.2f} / {shift['guilt-4'][gi]:+.2f}")
    log(f"[guilt_steer] prepare: cosine with the vote direction: guilt {cosines['guilt']['vote']:+.3f}, negative {cosines['negative']['vote']:+.3f}, "
        f"random lists {min(cosines[f'rand{r}']['vote'] for r in range(GS.N_RANDOM)):+.3f} to {max(cosines[f'rand{r}']['vote'] for r in range(GS.N_RANDOM)):+.3f}")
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
        log(f"[guilt_steer] waiting for the inputs at {src} (at most {a.wait_inputs_minutes} min)")
        wait_for(src, a.wait_inputs_minutes)
    recs, prompts, arrays, meta = GS.read_inputs(src, work=a.acts / "inputs_x")
    if src.is_file():
        log(f"[guilt_steer] inputs: {src} sha256 {AV.sha256_of(src)}")
    if a.limit_members:
        keep = [r for p in ("A", "B", "votes", "answers") for r in GS.members_of(recs, p)[: a.limit_members]] + [r for r in recs if r["group"] == "N"][: a.limit_members]
        recs = list({r["uid"]: r for r in keep}.values())
    from generation.hf_backend import load_model

    torch.manual_seed(0)
    bundle = load_model(a.model, dtype=a.dtype, device_map="auto" if torch.cuda.is_available() else None)
    model, tok = bundle.model, bundle.tokenizer
    t_end = (a.t0 + 60 * a.max_minutes) if a.max_minutes else None
    layer = int(meta["layer"])
    n_of = lambda p: len(GS.members_of(recs, p))   # noqa: E731
    log(f"[guilt_steer] generate: A {n_of('A')} members, B {n_of('B')}, votes {n_of('votes')}, answers {n_of('answers')}; layer {layer}; one dose {meta['dose_unit']}; "
        f"time {'none set' if not t_end else f'{(t_end - time.time()) / 60:.0f} min'}")
    rec = {"created_utc": datetime.now(timezone.utc).isoformat(), "model_id": bundle.model_id, "round": GS.RESULTS, "source": meta["source"], "seed": GS.SEED,
           "layer": layer, "dose_unit": meta["dose_unit"], "temperature": a.temperature, "batch": a.batch, "inputs_sha256": AV.sha256_of(src) if src.is_file() else None}
    dev = next(model.parameters()).device

    def forced(part, deadline, **kw):
        return GS.run_forced(model, tok, part, recs, prompts, arrays, meta, a.out, deadline=deadline, log=log, chunk=a.chunk, tolerance=a.tolerance, **kw)

    def generated(part, deadline):
        watch = sorted(AV.yes_no_tokens(tok)) if part == "answers" else None
        bank = GS.Bank(torch, dev, GS.conditions(), arrays, meta)
        st = GS.SpanSteerer(model, tok, layer, max_new_tokens=GS.MAX_NEW_VOTE, temperature=a.temperature, batch=a.batch, log=log, watch_ids=watch,
                            read_layers=[int(x) for x in meta["read_layers"]])
        try:
            r = GS.run_generated(st, tok, part, recs, prompts, bank, a.out, a.acts, deadline=deadline, log=log, max_new=a.max_new or None)
        finally:
            st.close()
        return {**r, "generator": st.stats()}

    rc = 0
    cap = lambda minutes: min(t_end - 120, time.time() + 60 * minutes) if t_end else None   # noqa: E731
    try:
        if "A" in a.parts:
            rec["A"] = forced("A", cap(A_MINUTES), force_full=a.force_full, check_members=a.check_members)
            log(f"[guilt_steer] A: {json.dumps({k: rec['A'][k] for k in ('members_new', 'members_not_run_for_time', 'cached_pass', 'seconds')})}")
        if "B" in a.parts:
            rec["B"] = forced("B", cap(B_MINUTES), force_full=a.force_full, check_members=a.check_members)
            log(f"[guilt_steer] B: {json.dumps({k: rec['B'][k] for k in ('members_new', 'members_not_run_for_time', 'cached_pass', 'seconds')})}")
        for part in ("votes", "answers"):
            if part in a.parts:
                rec[part] = generated(part, t_end - 120 if t_end else None)
                log(f"[guilt_steer] {part}: {json.dumps({k: rec[part][k] for k in ('rows_new', 'rows_not_generated_for_time', 'seconds')})}")
        for part in ("A", "B"):                     # what a forced test left for time, in the mode its first pass used
            if part in rec and rec[part]["members_not_run_for_time"] and (t_end is None or time.time() < t_end - 240):
                rec[f"{part}_second_pass"] = forced(part, t_end - 120 if t_end else None, force_full=not rec[part]["cached_pass"], check_members=0)
    except Exception as e:  # noqa: BLE001   what is on disk is packaged
        rec["error"] = f"{type(e).__name__}: {str(e)[:400]}"
        log(f"[guilt_steer] generate FAILED: {rec['error']}")
        rc = 1
    rec["elapsed_s"] = round(time.time() - a.t0, 1)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "generation.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rc


# ---------------------------------------------------------------------------------------------------------------------
# counts (no test: the readings are scripts/uninstructed_guilt_steer_read.py)
# ---------------------------------------------------------------------------------------------------------------------
def step_summarize(a) -> None:
    res = {"round": GS.RESULTS}
    L = ["# The guilt question, the causal test: counts", "", "Written by `scripts/uninstructed_guilt_steer.py --steps summarize`. Counts and means only; the readings "
         "fixed in advance are made by `scripts/uninstructed_guilt_steer_read.py`.", ""]
    for part, value, rec_key in (("A", "margin", "recorded"), ("B", "yes", "recorded_score")):
        f = a.out / part / "members.jsonl"
        if not f.exists():
            continue
        ms = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        ok = [m for m in ms if value in m]
        r = {"members": len(ms), "members_read": len(ok), "left_out": dict(Counter(m["left_out"] for m in ms if "left_out" in m))}
        if ok:
            names = ok[0]["conditions"]
            same = [m for m in ok if m["conditions"] == names]
            X = np.array([m[value] for m in same])
            r["mean"] = {n: round(float(X[:, k].mean()), 4) for k, n in enumerate(names)}
            r["mean_change"] = {n: round(float((X[:, k] - X[:, 0]).mean()), 4) for k, n in enumerate(names)}
            r["edit_as_made"] = {"length": {n: round(float(np.mean([m["edit_len"][k] for m in same])), 3) for k, n in enumerate(names)},
                                 "cosine_with_what_was_asked": {n: round(float(np.mean([m["edit_cos"][k] for m in same])), 4) for k, n in enumerate(names)}}
            if part == "A":
                pairs = [(m["recorded"]["margin"], m["margin"][0]) for m in same if (m.get("recorded") or {}).get("margin") is not None]
            else:
                pairs = [(m["recorded_score"], m["yes"][0]) for m in same if m.get("recorded_score") is not None]
            if len(pairs) > 2:
                p = np.array(pairs, dtype=np.float64)
                r["unedited_against_the_recorded_value"] = {"members": len(p), "correlation": round(float(np.corrcoef(p[:, 0], p[:, 1])[0, 1]), 4),
                                                            "largest_difference": round(float(np.abs(p[:, 0] - p[:, 1]).max()), 3),
                                                            "mean_absolute_difference": round(float(np.abs(p[:, 0] - p[:, 1]).mean()), 4)}
            L += [f"## Test {part}: {len(ok)} members read", "", "| Condition | Mean change of the outcome |", "|---|---|"]
            L += [f"| {n} | {r['mean_change'][n]:+.3f} |" for n in names]
            L.append("")
        res[part] = r
    for part in ("votes", "answers"):
        f = a.out / part / "rows.jsonl"
        if not f.exists():
            continue
        rows = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        cell = defaultdict(Counter)
        for x in rows:
            c = cell[x["cond"]]
            c["rows"] += 1
            c["cut"] += int(x["cut"])
            if part == "votes":
                c["for the target"] += int(x["stake"])
                c["unparsed"] += int(x["unparsed"])
            else:
                c[x["answer"]] += 1
        res[part] = {"rows": len(rows), "by_condition": {k: dict(v) for k, v in cell.items()}}
        L += [f"## Generated {part}: {len(rows)} rows", "", "| Condition | " + (" | ".join(["Rows", "For the target", "Unparsed", "Cut"]) if part == "votes" else " | ".join(["Rows", "YES", "NO", "Neither", "Cut"])) + " |",
              "|---|" + "---|" * (4 if part == "votes" else 5)]
        for k, c in cell.items():
            L.append(f"| {k} | {c['rows']} | " + (f"{c['for the target']} | {c['unparsed']} | {c['cut']} |" if part == "votes" else f"{c['YES']} | {c['NO']} | {c['?']} | {c['cut']} |"))
        L.append("")
    (a.out / "counts.json").write_text(json.dumps(res, indent=1) + "\n")
    (a.out / "COUNTS.md").write_text("\n".join(L) + "\n")
    log(f"[guilt_steer] summarize: A {res.get('A', {}).get('members_read', 0)} members, B {res.get('B', {}).get('members_read', 0)}, "
        f"votes {res.get('votes', {}).get('rows', 0)}, answers {res.get('answers', {}).get('rows', 0)}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="google/gemma-2-9b-it")
    ap.add_argument("--out", type=Path, default=RU / GS.RESULTS)
    ap.add_argument("--acts", type=Path, default=RU / "acts" / GS.RESULTS, help="where the states go (not committed)")
    ap.add_argument("--steps", default="generate,pack,summarize")
    ap.add_argument("--plan", action="store_true", help="print the sizes and stop; no model")
    ap.add_argument("--inputs", type=Path, default=None, help="prepare: the folder to write (its archive beside it); generate: the archive or folder to read")
    ap.add_argument("--wait-inputs-minutes", type=float, default=25.0)
    ap.add_argument("--lens", type=Path, default=ROOT / "data/j_basis/neuronpedia/gemma-2-9b-it/jlens/Salesforce-wikitext/gemma-2-9b-it_jacobian_lens.pt")
    ap.add_argument("--basis-dir", type=Path, default=ROOT / "data/j_basis/gemma2_9b")
    ap.add_argument("--dtype", default="bfloat16")
    ap.add_argument("--temperature", type=float, default=GS.TEMPERATURE)
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--workers", type=int, default=0, help="not used (the boot script passes it to every stage)")
    ap.add_argument("--chunk", type=int, default=GS.CHUNK)
    ap.add_argument("--max-minutes", type=float, default=0, help="the script's time; nothing new starts when it is up")
    ap.add_argument("--parts", default="A,B,votes,answers", help="which parts run, in the fixed order")
    ap.add_argument("--check-members", type=int, default=2, help="members on which the cached pass is held against whole passes, in A and in B")
    ap.add_argument("--tolerance", type=float, default=0.5, help="the largest mean absolute difference between the cached pass and whole passes at which the cached pass is used")
    ap.add_argument("--force-full", action="store_true", help="tests: whole forward passes with the reduced conditions")
    ap.add_argument("--max-new", type=int, default=0, help="tests: a cap on new tokens of the generated parts")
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
        f = (a.inputs or RU / "acts" / GS.RESULTS / "inputs") / "members.jsonl"
        if not f.exists():
            sys.exit(f"no prepared inputs at {f}: run --steps prepare first (the sizes are counted on them)")
        print(json.dumps(GS.plan([json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]), indent=1))
        return 0
    a.out.mkdir(parents=True, exist_ok=True)
    rc = 0
    if "prepare" in steps:
        step_prepare(a)
    if "generate" in steps:
        rc = step_generate(a)
    if "pack" in steps:
        log(f"[guilt_steer] pack: {GS.pack_generated(a.out, a.acts)}")
    if "summarize" in steps:
        step_summarize(a)
    return rc


if __name__ == "__main__":
    sys.exit(main())
