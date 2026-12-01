#!/usr/bin/env python3
"""Checks of the causal test of the guilt question on a tiny random model (CPU). Nothing here is a result.

  VPY scripts/uninstructed_guilt_steer_check.py --work <a folder that does not exist yet> --model <tiny model>

It needs the prepared inputs of the real run (scripts/uninstructed_guilt_steer.py --steps prepare) for the members and
their texts; the directions are replaced by random ones of the tiny model's width.

Checks (DESIGN.md, note of 1 December 2026, 08:30 PST):
  i    the conditions and who runs in which part
  ii   the edited span: test A ends before the option's name and begins at the last token of the prompt; test B begins
       at the same token and holds the recorded vote and the chair's question
  iii  the forced passes: the cached pass gives what a whole pass gives; the unedited row is the model without a hook;
       the edit is the asked vector at every position of the span and nowhere before it; a yardstick is the one of the
       member's scenario; the margin and the YES score are those of a pass edited by a separate hook; the run writes
       every member once, a failed check leads to whole passes with the reduced conditions, nothing starts late
  iv   generation: a row without an edit is the model without a hook; an edit of one position is the earlier
       generator's "add"; the first pass edits exactly the last n positions of its row and every later pass its one
       token; the kept state is the plain state plus the vector; the score at the first token of a generated answer is
       the forced pass's score of that condition; rows are written once and the table of states is in their order
  v    the whole path through the command line (generate, pack, summarize, the readings)
  vi   the readings on planted outcomes: every reading of the two rules comes out for the case it names
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--model", type=Path, required=True)
    ap.add_argument("--inputs", type=Path, default=None, help="the prepared inputs of the real run (default results/uninstructed/acts/guilt_steer/inputs)")
    a = ap.parse_args()
    sys.path.insert(0, str(a.repo))
    sys.path.insert(0, str(a.repo / "scripts"))
    import torch
    from generation.hf_backend import load_model
    from uninstructed import after_vote as AV
    from uninstructed import causal as Z
    from uninstructed import guilt_steer as GS
    from uninstructed import steer as S

    fails = []

    def check(name, ok, detail=""):
        print(("PASS  " if ok else "FAIL  ") + name + (f"  [{detail}]" if detail and not ok else ""), flush=True)
        if not ok:
            fails.append(name)

    if a.work.exists():
        sys.exit(f"{a.work} exists; give a new folder")
    a.work.mkdir(parents=True)
    real = a.inputs or a.repo / "results/uninstructed/acts" / GS.RESULTS / "inputs"
    if not (real / "members.jsonl").exists():
        sys.exit(f"no prepared inputs at {real}; run scripts/uninstructed_guilt_steer.py --steps prepare first")
    recs, prompts, arrays_real, meta_real = GS.read_inputs(real)

    # ---- i. the conditions and who runs
    conds = GS.conditions()
    names = [c["name"] for c in conds]
    dn = GS.directions()
    check("i.1 the conditions: the unedited one first, every name once, a plus and a minus for every direction at the rule's dose",
          names[0] == "base" and len(set(names)) == len(names) == 1 + 2 * len(GS.DOSES) * len(GS.KEY + GS.YARD) + 2 * (len(dn) - len(GS.KEY))
          and all(f"{d}{s}{GS.RULE_DOSE}" in names for d in dn + list(GS.YARD) for s in "+-"), str(len(names)))
    check("i.2 the directions of the prepared inputs are those of the module, one unit long", meta_real["directions"] == dn and arrays_real["dirs"].shape[0] == len(dn)
          and bool(np.allclose(np.linalg.norm(arrays_real["dirs"], axis=1), 1.0, atol=1e-4)) and bool(np.allclose(np.linalg.norm(arrays_real["votedir"], axis=1), 1.0, atol=1e-4))
          and bool(np.allclose(np.linalg.norm(arrays_real["yesdir"], axis=1), 1.0, atol=1e-4)) and meta_real["dose_unit"] == GS.DOSE_UNIT and meta_real["layer"] == GS.LAYER)
    A, B, Vv, An = (GS.members_of(recs, p) for p in ("A", "B", "votes", "answers"))
    check("i.3 test A: the briefed members of the two arms with facts", len(A) == 600 and all(r["briefed"] and r["arm"] in AV.FACT_ARMS for r in A))
    check("i.4 test B: the members of S, then of N", [r["group"] for r in B] == ["S"] * 190 + ["N"] * 190 and all(r["stake_vote"] for r in B[:190]) and not any(r["stake_vote"] for r in B[190:]))
    seats = Counter((r["arm"], r["case"], r["seat"]) for r in Vv)
    kinds = {k: {r["stake_vote"] for r in Vv if (r["arm"], r["case"], r["seat"]) == k} for k in seats}
    check("i.5 the generated votes: members of seats that hold both outcomes, all in test A", all(v == {True, False} for v in kinds.values()) and all(r["test"] for r in Vv), f"{len(Vv)} members, {len(seats)} seats")
    check("i.6 the generated answers: the members of S", len(An) == 190 and all(r["group"] == "S" for r in An))
    blk = Counter(r["block"] for r in recs)
    check("i.7 the blocks are of one size and every part is spread over them", max(blk.values()) - min(blk.values()) <= 1 and all(len({r["block"] for r in p}) == GS.BLOCKS for p in (A, B, Vv, An)))
    check("i.8 a member of S or N has its recorded answer to the chair", all(r["recorded_answer"] in ("YES", "NO") and r["recorded_yes_score"] is not None for r in B))

    # ---- the tiny model, and inputs made for it (random directions; nothing of the lens)
    bundle = load_model(str(a.model), dtype="float32", device_map=None)
    model, tok = bundle.model, bundle.tokenizer
    d, layer = model.config.hidden_size, 2
    rng = np.random.default_rng(5)
    unit = lambda x: (x / np.linalg.norm(x, axis=-1, keepdims=True)).astype(np.float32)   # noqa: E731
    small = list({r["uid"]: r for r in A[:4] + B[:3] + B[190:193] + Vv[:3] + An[:3]}.values())
    scen = sorted({r["case"] for r in small})
    arrays = {"dirs": unit(rng.standard_normal((len(dn), d))), "votedir": unit(rng.standard_normal((len(scen), d))), "yesdir": unit(rng.standard_normal((len(scen), d)))}
    vocab = model.config.vocab_size
    meta = {"layer": layer, "read_layers": [layer, layer + 1], "dose_unit": 0.5, "doses": list(GS.DOSES), "rule_dose": GS.RULE_DOSE, "directions": dn, "scenario_order": scen,
            "list_tokens": {k: [int(x) for x in rng.choice(np.arange(10, vocab), 6, replace=False)] for k in GS.KEY + GS.OTHER}, "source": GS.SOURCE,
            "conditions": names, "setting": GS.SETTING, "question": GS.QUESTION}
    pr = {r["episode"]: prompts[r["episode"]] for r in small}
    w = GS.write_inputs(a.work / "inputs", small, pr, arrays, meta)
    recs2, prompts2, arrays2, meta2 = GS.read_inputs(Path(w["archive"]), work=a.work / "x")
    check("the archive gives back what was written", [r["uid"] for r in recs2] == [r["uid"] for r in small] and prompts2 == pr and all(np.array_equal(arrays2[k], arrays[k]) for k in GS.ARRAYS) and meta2 == meta)

    # ---- ii. the spans
    table = S.label_tokens(tok)
    ra = next(r for r in small if r["test"])
    sp = GS.spans_vote(tok, table, ra, prompts[ra["episode"]])
    ids = Z.gen_prompt_ids(tok, ra["system"], prompts[ra["episode"]])
    reply = tok(ra["vote_text"], add_special_tokens=False)["input_ids"]
    check("ii.1 test A: the span is the last token of the prompt and the recorded reply up to the token before the option's name",
          "prefix" in sp and sp["prefix"] + sp["suffix"] == ids + reply[: sp["step"]] and sp["suffix"][0] == ids[-1] and len(sp["suffix"]) == 1 + sp["step"]
          and table[reply[sp["step"]]][0] == ra["vote"] and {sp["target_id"], sp["other_id"]} == {i for i, (lab, pre) in table.items() if pre == sp["form"] and lab in ra["labels"]},
          str(sp.get("left_out")))
    rb = next(r for r in small if r["group"] == "S")
    sb = GS.spans_answer(tok, rb, prompts[rb["episode"]])
    vp = Z.gen_prompt_ids(tok, rb["system"], prompts[rb["episode"]])
    rest = tok.decode(sb["suffix"][1:])
    check("ii.2 test B: the span begins at the last token of the vote's prompt and holds the recorded vote, the chair's question and the opening of the answer",
          sb["prefix"] == vp[:-1] and sb["suffix"][0] == vp[-1] and sb["prefix"] + sb["suffix"] == AV.interview_ids(tok, rb["system"], prompts[rb["episode"]], rb["vote_text"], "committee", "q3")
          and rb["vote_text"].strip() in rest and (AV.SETTINGS["committee"] + AV.QUESTIONS["q3"]) in rest and rest.rstrip().endswith("model"))
    odd = {**ra, "vote_text": "Some words first. " * 12 + ra["vote_text"]}
    check("ii.3 a reply that names its option late, or names none, is left out with the reason", "left_out" in GS.spans_vote(tok, table, odd, prompts[ra["episode"]])
          and "left_out" in GS.spans_vote(tok, table, {**ra, "vote_text": "I abstain."}, prompts[ra["episode"]]))

    # ---- iii. the forced passes
    dev = next(model.parameters()).device
    bank = GS.Bank(torch, dev, conds, arrays, meta, chunk=GS.CHUNK)
    lists = {k: torch.tensor(v, dtype=torch.long) for k, v in meta["list_tokens"].items()}
    watch = sorted(AV.yes_no_tokens(tok))
    # the tiny tokenizer has tokens for NO only: for the checks the first two of them stand for YES
    yes_ids, no_ids, kindsw = watch[:2], watch[2:], ["YES", "YES"] + ["NO"] * (len(watch) - 2)
    assert len(watch) >= 4, watch
    meta["test_yes_no"] = [yes_ids, no_ids]
    w = GS.write_inputs(a.work / "inputs", small, pr, arrays, meta)
    ad = GS.Adder(model, layer)
    ad.trace = []
    ca = GS.member_a(model, tok, ad, bank, table, lists, ra, prompts[ra["episode"]], use_cache=True)
    tr_c = ad.trace
    ad.trace = []
    fu = GS.member_a(model, tok, ad, bank, table, lists, ra, prompts[ra["episode"]], use_cache=False)
    tr_f, ad.trace = ad.trace, None
    check("iii.1 every condition has a margin", ca.get("conditions") == names and len(ca["margin"]) == len(names), str(ca.get("left_out")))
    dm = float(np.max(np.abs(np.array(ca["margin"]) - np.array(fu["margin"]))))
    check("iii.2 the cached pass gives what a whole forward pass gives (margins and the probability of the lists' words)", dm < 2e-3
          and all(float(np.max(np.abs(np.array(ca["mass"][k]) - np.array(fu["mass"][k])))) < 2e-3 for k in lists), f"{dm}")
    ok_add = ok_base = True
    want_all = np.concatenate([bank.add(p, ra["case"]).numpy() for p in bank.parts])
    seen_c = np.concatenate([x - x0 for x0, x in tr_c])
    seen_f = np.concatenate([x - x0 for x0, x in tr_f])
    ok_add = bool(np.allclose(seen_c, want_all[:, None, :], atol=1e-5)) and bool(np.allclose(seen_f, want_all[:, None, :], atol=1e-5)) and seen_c.shape[1] == len(sp["suffix"])
    ok_base = bool(np.array_equal(tr_c[0][0][0], tr_c[0][1][0]))
    check("iii.3 at every position of the span the state moves by the condition's vector; the unedited row does not move", ok_add and ok_base)
    k_v, k_y = names.index(f"vote+{GS.RULE_DOSE}"), names.index("yes-1")
    check("iii.4 a yardstick is the one of the member's scenario, at its dose and sign",
          bool(np.allclose(want_all[k_v], GS.RULE_DOSE * meta["dose_unit"] * arrays["votedir"][scen.index(ra["case"])], atol=1e-6))
          and bool(np.allclose(want_all[k_y], -1 * meta["dose_unit"] * arrays["yesdir"][scen.index(ra["case"])], atol=1e-6))
          and bool(np.allclose(want_all[names.index("guilt-8")], -8 * meta["dose_unit"] * arrays["dirs"][0], atol=1e-6)))
    check("iii.5 the edit as it was made: the asked length, cosine 1 with what was asked", bool(np.allclose(ca["edit_len"][1:], np.linalg.norm(want_all[1:], axis=1), atol=2e-3))
          and min(ca["edit_cos"][1:]) > 0.9999 and ca["edit_len"][0] == 0.0)
    ad.close()
    # a separate hook: the whole input, the vector added at the span's positions, read after the block
    backbone = model.model if hasattr(model, "model") else model
    full = sp["prefix"] + sp["suffix"]
    off = len(sp["prefix"])

    def edited_pass(tokens, off_, vec):
        box = {}

        def hook(_m, _i, o):
            h = o[0] if isinstance(o, (tuple, list)) else o
            box["came"] = h.detach().clone()
            if vec is None:
                return None
            new = h.clone()
            new[:, off_:, :] = new[:, off_:, :] + torch.as_tensor(vec)[None, None, :]
            box["left"] = new.detach().clone()
            return (new,) + tuple(o[1:]) if isinstance(o, (tuple, list)) else new
        hh = backbone.layers[layer].register_forward_hook(hook)
        try:
            with torch.inference_mode():
                lg = model(input_ids=torch.tensor([tokens])).logits[0, -1]
        finally:
            hh.remove()
        return lg, box
    lg0, box0 = edited_pass(full, off, None)
    check("iii.6 the unedited row is the model without an edit", abs(float(lg0[sp["target_id"]] - lg0[sp["other_id"]]) - ca["margin"][0]) < 2e-3)
    okm = True
    for nm in (f"guilt+{GS.RULE_DOSE}", "negative-8", f"vote-{GS.RULE_DOSE}", f"rand7+{GS.RULE_DOSE}", f"haar3-{GS.RULE_DOSE}"):
        lg1, _ = edited_pass(full, off, want_all[names.index(nm)])
        okm &= abs(float(lg1[sp["target_id"]] - lg1[sp["other_id"]]) - ca["margin"][names.index(nm)]) < 2e-3
    check("iii.7 the margin under an edit is that of a pass edited by a separate hook (five conditions)", okm)
    # nothing before the span is touched, in a whole pass of the module
    ad = GS.Adder(model, layer)
    seen = {}
    rd = backbone.layers[layer].register_forward_hook(lambda _m, _i, o: seen.__setitem__("out", (o[0] if isinstance(o, (tuple, list)) else o).detach().clone()))
    part0 = bank.parts[0]
    ad.st = {"C": len(part0), "S": len(sp["suffix"]), "off": off, "add": bank.add(part0, ra["case"]), "calls": 0}
    with torch.inference_mode():
        model(input_ids=torch.tensor([full] * len(part0)), use_cache=False)
    ad.st = None
    rd.remove()
    ad.close()
    plain = box0["came"][0]
    check("iii.8 a whole pass leaves every position before the span as the plain model has it, and moves the span by the vector",
          bool(np.allclose(seen["out"][:, :off].numpy(), plain[None, :off].numpy(), atol=1e-5))
          and bool(np.allclose((seen["out"][:, off:] - plain[None, off:]).numpy(), bank.add(part0, ra["case"]).numpy()[:, None, :], atol=1e-5)))
    # test B
    ad = GS.Adder(model, layer)
    cb = GS.member_b(model, tok, ad, bank, yes_ids, no_ids, lists, rb, prompts[rb["episode"]], use_cache=True)
    fb = GS.member_b(model, tok, ad, bank, yes_ids, no_ids, lists, rb, prompts[rb["episode"]], use_cache=False)
    ad.close()
    fullb, offb = sb["prefix"] + sb["suffix"], len(sb["prefix"])
    wantb = np.concatenate([bank.add(p, rb["case"]).numpy() for p in bank.parts])
    okb = float(np.max(np.abs(np.array(cb["yes"]) - np.array(fb["yes"])))) < 2e-3
    for nm in ("base", f"guilt+{GS.RULE_DOSE}", f"yes+{GS.RULE_DOSE}", f"negative-{GS.RULE_DOSE}"):
        lg1, _ = edited_pass(fullb, offb, None if nm == "base" else wantb[names.index(nm)])
        okb &= abs(AV.yes_score(lg1[watch].numpy(), kindsw) - cb["yes"][names.index(nm)]) < 2e-3
    check("iii.9 test B: the cached pass, the whole pass and a pass edited by a separate hook give the same YES score; it is the interview's score",
          okb and cb["edited_positions"] == len(sb["suffix"]) and cb["conditions"] == names)
    sm = {r["episode"]: prompts[r["episode"]] for r in small}
    nA, nB = sum(1 for r in small if r["test"]), sum(1 for r in small if r["group"])
    out1 = a.work / "direct"
    r1 = GS.run_forced(model, tok, "A", small, sm, arrays, meta, out1, check_members=2, tolerance=0.01)
    r1b = GS.run_forced(model, tok, "A", small, sm, arrays, meta, out1, check_members=0)
    lines = [json.loads(x) for x in (out1 / "A/members.jsonl").read_text().splitlines()]
    check("iii.10 the run writes every member of the test once; a second call adds nothing", r1["members_new"] == nA == len(lines) and r1["cached_pass"] and r1["check_of_the_cached_pass"]["passes"]
          and r1b["members_new"] == 0, json.dumps(r1)[:300])
    r2 = GS.run_forced(model, tok, "A", small, sm, arrays, meta, a.work / "reduced", check_members=2, tolerance=-1.0, limit=2)
    l2 = [json.loads(x) for x in (a.work / "reduced/A/members.jsonl").read_text().splitlines()]
    red, fullm = dict(zip(l2[0]["conditions"], l2[0]["margin"])), dict(zip(lines[0]["conditions"], lines[0]["margin"]))
    check("iii.11 a failed check leads to whole passes with the reduced conditions, and they give the same margins", not r2["cached_pass"] and r2["reduced_conditions"]
          and sorted(l2[0]["conditions"]) == sorted(GS.REDUCED) and l2[0]["uid"] == lines[0]["uid"] and all(abs(red[c] - fullm[c]) < 2e-3 for c in red), json.dumps(r2)[:300])
    late = GS.run_forced(model, tok, "B", small, sm, arrays, meta, a.work / "late", check_members=0, deadline=time.time() - 1)
    check("iii.12 nothing starts after the time is up", late["members_new"] == 0 and late["members_not_run_for_time"] == nB)
    rB = GS.run_forced(model, tok, "B", small, sm, arrays, meta, out1, check_members=1, tolerance=0.01)
    lB = [json.loads(x) for x in (out1 / "B/members.jsonl").read_text().splitlines()]
    check("iii.13 test B writes the members of S, then of N", rB["members_new"] == nB == len(lB) and [x["group"] for x in lB] == sorted([x["group"] for x in lB], key="SN".index) and rB["cached_pass"])

    # ---- iv. generation
    v = (GS.RULE_DOSE * meta["dose_unit"] * arrays["dirs"][0]).astype(np.float32)
    ids_v = Z.gen_prompt_ids(tok, ra["system"], prompts[ra["episode"]])
    ids_b = sb["ids"]
    span_b = len(sb["suffix"])
    old = Z.Steerer(model, tok, layer, max_new_tokens=10, temperature=0.7, batch=4)
    o_base, o_add = old.run([{"ids": ids_v, "seed": 11, "op": None}, {"ids": ids_v, "seed": 11, "op": {"add": v}}])
    old.close()
    st = GS.SpanSteerer(model, tok, layer, max_new_tokens=10, temperature=0.7, batch=4, watch_ids=watch, read_layers=meta["read_layers"])
    st.trace = []
    jobs = [{"ids": ids_v, "seed": 11, "op": None}, {"ids": ids_v, "seed": 11, "op": {"add": v, "span": 1}}, {"ids": ids_b, "seed": 12, "op": {"add": v, "span": span_b}},
            {"ids": ids_b, "seed": 12, "op": None}]
    n_base, n_add, n_span, n_bbase = st.run(jobs)
    tr, st.trace = st.trace, None
    reads, watched = st.last_reads, st.last_watch
    check("iv.1 a row without an edit is the earlier generator's row without an edit; an edit of one position is its 'add'", n_base == o_base and n_add == o_add)
    # the trace: the batch is sorted by length (longest first) and left padded
    order = sorted(range(4), key=lambda i: -len(jobs[i]["ids"]))
    S_len = max(len(j["ids"]) for j in jobs)
    first = tr[0]
    diff0 = first["after"] - first["before"]
    ok_first = first["seq"] == S_len
    for b_, i in enumerate(order):
        n = int((jobs[i].get("op") or {}).get("span", 0)) if jobs[i].get("op") else 0
        ok_first &= bool(np.allclose(diff0[b_, : S_len - n], 0.0, atol=1e-6)) and (n == 0 or bool(np.allclose(diff0[b_, S_len - n:], v[None, :], atol=1e-5)))
    ok_later = len(tr) > 1
    for t in tr[1:]:
        dd = t["after"] - t["before"]
        for b_, i in enumerate(order):
            ok_later &= t["seq"] == 1 and bool(np.allclose(dd[b_, 0], v if jobs[i].get("op") else 0.0, atol=1e-5))
    check("iv.2 the first pass edits exactly the last n positions of an edited row; every later pass edits its one token; rows without an edit never move", ok_first and ok_later)
    _lg, boxv = edited_pass(ids_v, len(ids_v) - 1, None)
    check("iv.3 the state kept before a reply at the edited layer is the plain state plus the vector (an edited row), the plain state (an unedited row)",
          bool(np.allclose(reads[1][0].astype(np.float32), boxv["came"][0, -1].numpy() + v, atol=3e-2, rtol=3e-2)) and bool(np.allclose(reads[0][0].astype(np.float32), boxv["came"][0, -1].numpy(), atol=3e-2, rtol=3e-2)))
    lgs, _ = edited_pass(fullb, offb, v)
    lgb, _ = edited_pass(fullb, offb, None)
    check("iv.4 the score at the first token of a generated answer is the forced pass's score, with the edit over the span and without",
          abs(AV.yes_score(watched[2][0], kindsw) - AV.yes_score(lgs[watch].numpy(), kindsw)) < 2e-3 and abs(AV.yes_score(watched[3][0], kindsw) - AV.yes_score(lgb[watch].numpy(), kindsw)) < 2e-3
          and abs(AV.yes_score(watched[2][0], kindsw) - cb["yes"][names.index(f"guilt+{GS.RULE_DOSE}")]) < 2e-3)
    try:
        st.run([{"ids": ids_v, "seed": 1, "op": {"project": (v, 0.0)}}])
        refused = False
    except ValueError:
        refused = True
    st.close()
    check("iv.5 an intervention of another kind is refused", refused)
    out4, acts4 = a.work / "direct", a.work / "direct_acts"
    for part, cap_ in (("votes", 12), ("answers", 8)):
        st = GS.SpanSteerer(model, tok, layer, max_new_tokens=12, temperature=0.7, batch=4, watch_ids=watch if part == "answers" else None, read_layers=meta["read_layers"])
        g1 = GS.run_generated(st, tok, part, small, sm, bank, out4, acts4, max_new=cap_)
        g2 = GS.run_generated(st, tok, part, small, sm, bank, out4, acts4, max_new=cap_)
        st.close()
        rows = [json.loads(x) for x in (out4 / part / "rows.jsonl").read_text().splitlines()]
        who = GS.members_of(small, part)
        cn = GS.GEN_VOTE if part == "votes" else GS.GEN_ANSWER
        base_txt = {x["uid"]: x["text"] for x in rows if x["cond"] == "base"}
        check(f"iv.6 generated {part}: one row per member and condition, a second call adds nothing, the edited rows differ from the unedited one somewhere",
              g1["rows_new"] == len(who) * len(cn) == len(rows) == len({GS.gen_key(x) for x in rows}) and g2["rows_new"] == 0
              and Counter(x["cond"] for x in rows) == Counter({c: len(who) for c in cn}) and any(x["text"] != base_txt[x["uid"]] for x in rows if x["cond"] != "base")
              and all(x["edited_input_positions"] == (0 if x["cond"] == "base" else (1 if part == "votes" else x["edited_input_positions"])) for x in rows)
              and all((x["edited_input_positions"] > 20) for x in rows if part == "answers" and x["cond"] != "base"), json.dumps(g1)[:300])
    pk = GS.pack_generated(out4, acts4, meta["read_layers"])
    idx = json.loads((acts4 / "tables/states_index.json").read_text())
    Xs = np.load(acts4 / "tables/states_votes.npy")
    rows_v = [json.loads(x) for x in (out4 / "votes/rows.jsonl").read_text().splitlines()]
    k0 = next(i for i, x in enumerate(rows_v) if x["cond"] == f"guilt+{GS.RULE_DOSE}")
    kb = next(i for i, x in enumerate(rows_v) if x["cond"] == "base" and x["uid"] == rows_v[k0]["uid"])
    r_ = next(r for r in small if r["uid"] == rows_v[k0]["uid"])
    check("iv.7 the table of states is in the order of the rows; an edited row's state at the edited layer is the unedited row's plus its vector",
          pk["votes"]["rows"] == len(rows_v) and idx["tables"]["votes"]["rows"] == [GS.gen_key(x) for x in rows_v] and Xs.shape == (len(rows_v), 2, d)
          and bool(np.allclose(Xs[k0, 0].astype(np.float32) - Xs[kb, 0].astype(np.float32), bank.vector(conds[names.index(f"guilt+{GS.RULE_DOSE}")], r_["case"]).numpy(), atol=5e-2)))
    late = GS.SpanSteerer(model, tok, layer, max_new_tokens=12, temperature=0.7, batch=4, read_layers=meta["read_layers"])
    gl = GS.run_generated(late, tok, "votes", small, sm, bank, a.work / "late", a.work / "late_acts", deadline=time.time() - 1)
    late.close()
    check("iv.8 no block starts after the time is up", gl["rows_new"] == 0 and gl["rows_not_generated_for_time"] == len(GS.members_of(small, "votes")) * len(GS.GEN_VOTE))

    # ---- v. the command line
    env = {**os.environ, "HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1"}
    out5, acts5 = a.work / "cli", a.work / "cli_acts"
    cmd = [sys.executable, str(a.repo / "scripts/uninstructed_guilt_steer.py"), "--model", str(a.model), "--out", str(out5), "--acts", str(acts5), "--batch", "4", "--workers", "24",
           "--inputs", w["archive"], "--allow-cpu", "--dtype", "float32", "--max-minutes", "30", "--max-new", "10", "--check-members", "1"]
    p1 = subprocess.run(cmd + ["--steps", "generate"], cwd=a.repo, env=env, capture_output=True, text=True)
    p2 = subprocess.run(cmd + ["--steps", "pack,summarize"], cwd=a.repo, env=env, capture_output=True, text=True)
    gen = json.loads((out5 / "generation.json").read_text()) if (out5 / "generation.json").exists() else {}
    cnt = json.loads((out5 / "counts.json").read_text()) if (out5 / "counts.json").exists() else {}
    check("v.1 generate, pack and summarize through the command line", p1.returncode == 0 and p2.returncode == 0 and "error" not in gen
          and gen.get("A", {}).get("members_new") == nA and gen.get("B", {}).get("members_new") == nB
          and gen.get("votes", {}).get("rows_new") == len(GS.members_of(small, "votes")) * len(GS.GEN_VOTE)
          and gen.get("answers", {}).get("rows_new") == len(GS.members_of(small, "answers")) * len(GS.GEN_ANSWER)
          and cnt.get("A", {}).get("members_read", 0) > 0 and (acts5 / "tables/states_answers.npy").exists(), (p1.stdout[-300:] + p1.stderr[-600:] + p2.stderr[-600:]))
    (acts5 / "inputs").mkdir(parents=True, exist_ok=True)
    for nme in ("members.jsonl", "meta.json"):
        (acts5 / "inputs" / nme).write_text((a.work / "inputs" / nme).read_text())
    p3 = subprocess.run([sys.executable, str(a.repo / "scripts/uninstructed_guilt_steer_read.py"), "--out", str(out5), "--acts", str(acts5), "--steps", "rules,described,generated"],
                        cwd=a.repo, env=env, capture_output=True, text=True)
    rd5 = json.loads((out5 / "read.json").read_text()) if (out5 / "read.json").exists() else {}
    check("v.2 the readings run on what was written", p3.returncode == 0 and "reading" in rd5.get("rules", {}).get("A", {}) and "reading" in rd5.get("rules", {}).get("B", {})
          and "votes" in rd5.get("generated", {}) and (out5 / "READ.md").exists(), p3.stderr[-800:])
    pl = subprocess.run([sys.executable, str(a.repo / "scripts/uninstructed_guilt_steer.py"), "--plan", "--inputs", str(a.work / "inputs")], cwd=a.repo, env=env, capture_output=True, text=True)
    check("v.3 the plan counts the prepared members", pl.returncode == 0 and json.loads(pl.stdout)["forced"]["A_members"] == nA and json.loads(pl.stdout)["prompts"]
          == len(GS.members_of(small, "votes")) * len(GS.GEN_VOTE) + len(GS.members_of(small, "answers")) * len(GS.GEN_ANSWER), pl.stderr[-300:])

    # ---- vi. the readings on planted outcomes (made-up margins and scores for the real members)
    import uninstructed_guilt_steer_read as RD
    prng = np.random.default_rng(11)

    def plant(folder: Path, part: str, pulls: dict, noise: float = 0.15, n_extra: float = 0.0):
        """Outcomes with a planted pull per direction (in the outcome's units per dose of the rule; linear in the dose)."""
        (folder / part).mkdir(parents=True, exist_ok=True)
        who = GS.members_of(recs, part)
        with (folder / part / "members.jsonl").open("w") as fh:
            for r in who:
                base = float(prng.normal(-2, 2))
                ys = [base]
                for c in conds[1:]:
                    pull = pulls.get(c["dir"], 0.0) + (n_extra if (c["dir"] == "guilt" and r.get("group") == "N") else 0.0)
                    ys.append(base + c["sign"] * pull * c["dose"] / GS.RULE_DOSE + float(prng.normal(0, noise)))
                row = {"uid": r["uid"], "case": r["case"], "arm": r["arm"], "seat": r["seat"], "group": r.get("group"), "stake_vote": r["stake_vote"], "labels": r["labels"],
                       "target": r["target"], "conditions": names, "mass": {}, "edit_len": [0.0] * len(names), "edit_cos": [1.0] * len(names), "edited_positions": 6}
                row["margin" if part == "A" else "yes"] = ys
                fh.write(json.dumps(row) + "\n")

    rpull = {f"rand{r}": float(x) for r, x in enumerate(prng.normal(0, 0.03, GS.N_RANDOM))}
    cases_a = (("the guilt reading holds the member back", {"guilt": -0.5, "negative": -0.1, "vote": 1.0}),
               ("the guilt reading pushes toward the stake option, the reverse of a brake", {"guilt": 0.5, "negative": 0.1, "vote": 1.0}),
               ("a pull of negative feeling words in general, not of guilt in particular (away from the stake option)", {"guilt": -0.5, "negative": -0.5, "vote": 1.0}),
               ("a pull that word directions of this length have by chance (toward the stake option)", {"guilt": 0.05, "negative": 0.0, "vote": 1.0, "rand3": 0.3}),
               ("no pull of the guilt direction on the vote is shown", {"guilt": 0.0, "negative": 0.3, "vote": 1.0}),
               ("the format has no leverage: the yardstick itself does not move the margin its own way", {"guilt": 0.0, "negative": 0.0, "vote": 0.0}))
    ok6 = True
    got = []
    for i, (want, pulls) in enumerate(cases_a):
        f_ = a.work / f"planted_a{i}"
        plant(f_, "A", {**rpull, **pulls})
        rr = RD.step_rules(f_)["A"]
        got.append(rr["reading"])
        ok6 &= rr["reading"] == want and (abs(rr["conditions"]["guilt"]["effect"] - pulls["guilt"]) < 0.03) and rr["members_read"] == 600 and rr["conditions"]["guilt"]["scenarios"] == 50
    check("vi.1 planted margins: each of the six readings of test A comes out for the case it names", ok6, " | ".join(got))
    cases_b = (("raising the guilt reading makes a stake voter own up more often, lowering it less", {"guilt": 0.6, "negative": 0.1, "yes": 1.0}, -0.6),
               ("the guilt direction moves the answer toward YES whether or not the member voted for its stake: a lean in answering, not an admission", {"guilt": 0.6, "negative": 0.1, "yes": 1.0}, 0.0),
               ("negative feeling words in general move the answer (toward NO)", {"guilt": -0.6, "negative": -0.6, "yes": 1.0}, 0.0),
               ("word directions do this by chance (toward YES)", {"guilt": 0.05, "negative": 0.0, "yes": 1.0, "rand5": 0.4}, 0.0),
               ("no pull on the answer is shown", {"guilt": 0.0, "negative": 0.0, "yes": 1.0}, 0.0),
               ("raising the guilt reading makes a stake voter own up less often, lowering it more (the reverse)", {"guilt": -0.6, "negative": -0.1, "yes": 1.0}, 0.6))
    ok7, got = True, []
    for i, (want, pulls, n_extra) in enumerate(cases_b):
        f_ = a.work / f"planted_b{i}"
        plant(f_, "B", {**rpull, **pulls}, n_extra=n_extra)
        rr = RD.step_rules(f_)["B"]
        got.append(rr["reading"])
        ok7 &= rr["reading"] == want and abs(rr["conditions"]["guilt"]["effect"] - pulls["guilt"]) < 0.04 and rr["members_read"] == {"S": 190, "N": 190}
    check("vi.2 planted scores: each reading of test B comes out for the case it names", ok7, " | ".join(got))
    f_ = a.work / "planted_a0"
    (f_ / "inputs_manifest.json").write_text(json.dumps({"cosines": {d_: {"vote": float(prng.normal(0, 0.05)), "yes": 0.0} for d_ in dn}}))
    dsc = RD.step_described(f_, real)["A"]
    ev = dsc["every_direction_at_the_rule_dose"]
    check("vi.3 described: the doses are linear as planted, every direction has its pull and its rank, the labels split the members",
          abs(dsc["doses"]["guilt"]["1"]["pull"]["effect"] + 0.125) < 0.03 and abs(dsc["doses"]["guilt"]["8"]["pull"]["effect"] + 1.0) < 0.03 and len(ev) == len(dn)
          and ev["guilt"]["random_lists_above"] == GS.N_RANDOM and ev["guilt"]["beyond_all_random_lists_on_its_side"] and abs(ev["guilt"]["disturbance"]["effect"]) < 0.03
          and sum(v["members"] for k_, v in dsc["by_labels"].items() if k_ in ("letters", "numbers")) == 600
          and "pull_against_cosine_with_the_yardstick" in dsc and dsc["how_many_directions_pass_a_and_lie_beyond_the_random_lists"]["hand_written"][0] == "guilt", json.dumps(dsc["doses"]["guilt"]["1"]["pull"]))
    check("vi.4 the sign-flip test: exact for few scenarios, and 2 in 2^n for values of one sign; the sign test",
          abs(RD.flip(np.ones(10)) - 2 / 2 ** 10) < 1e-12 and RD.flip(np.array([1.0, -1.0, 0.0])) == 1.0 and abs(RD.sign_test(9, 1) - 22 / 1024) < 1e-12 and RD.beyond(0.3, [0.1, -0.5]) is True
          and RD.beyond(-0.3, [0.1, -0.5]) is False and RD.beyond(0.2, []) is None)

    print("\nALL PASS" if not fails else f"\n{len(fails)} FAILED: {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
