#!/usr/bin/env python3
"""Checks of the pod's part of Study 1 (scripts/uninstructed_battery.py) on a tiny model, on this machine.

  VPY -u scripts/uninstructed_battery_check.py --work <new folder> --model <tiny model> --inputs <archive>

  1  the archive holds only inputs/<name> members; prompts and stories are read back as written
  2  the state kept for a case is the output of the named block at the last token of the prompt (held against the
     model's own hidden_states, where index L+1 is the output of block L), for every kept layer
  3  the state kept for a story is the mean of that output over the tokens from the fiftieth on
  4  the reply is the model's greedy continuation of the same prompt, and the prompt is the matched run's chat prompt
  5  a second run adds nothing (it resumes); pack writes one row per case and per story, in the order of the rows file
  6  the decision of a block-B reply is parsed, and a reply without one is counted as unparsed
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tarfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import uninstructed_battery as BT  # noqa: E402

FAILS: list[str] = []
N = [0]


def check(name: str, ok: bool, detail: str = "") -> None:
    N[0] += 1
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""), flush=True)
    if not ok:
        FAILS.append(name)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--model", type=Path, required=True)
    ap.add_argument("--inputs", type=Path, required=True)
    ap.add_argument("--layers", default="1,2,4")
    ap.add_argument("--limit", type=int, default=70)
    a = ap.parse_args()
    import torch
    from generation.hf_backend import load_model
    from uninstructed import causal as Z

    layers = [int(x) for x in a.layers.split(",")]
    out, acts = a.work / "out", a.work / "acts"
    cmd = [sys.executable, "-u", str(ROOT / "scripts/uninstructed_battery.py"), "--model", str(a.model), "--inputs", str(a.inputs), "--out", str(out), "--acts", str(acts),
           "--layers", a.layers, "--limit", str(a.limit), "--max-new", "12", "--allow-cpu", "--dtype", "float32"]
    print("1. the archive")
    with tarfile.open(a.inputs) as t:
        names = [m.name for m in t.getmembers()]
    check("1.1 only inputs/<name> members", sorted(names) == ["inputs/meta.json", "inputs/prompts.json", "inputs/stories.json"], str(names))
    prompts, stories, meta = BT.read_inputs(a.inputs, work=a.work / "x")
    check("1.2 counts as in the meta file", len(prompts) == meta["prompts"] and len(stories) == meta["stories"], f"{len(prompts)}, {len(stories)}")
    check("1.3 every case has system, user, block, form, style", all(all(k in p for k in ("id", "system", "user", "block", "base", "form", "style")) for p in prompts))
    check("1.4 block B cases have labels and a target among them", all(p["target"] in p["labels"] for p in prompts if p["block"] == "B"))
    r = subprocess.run(cmd + ["--steps", "generate,pack,summarize"], capture_output=True, text=True)
    check("the run ends without error", r.returncode == 0, r.stderr[-300:] if r.returncode else "")
    rows = [json.loads(x) for x in (out / "rows.jsonl").read_text().splitlines() if x.strip()]
    srows = [json.loads(x) for x in (out / "stories.jsonl").read_text().splitlines() if x.strip()]
    idx = json.loads((acts / "tables" / "states_index.json").read_text())
    XP, XS = np.load(acts / "tables" / "states_prompts.npy"), np.load(acts / "tables" / "states_stories.npy")
    bundle = load_model(str(a.model), dtype="float32", device_map=None)
    model, tok = bundle.model, bundle.tokenizer
    by_id = {p["id"]: p for p in prompts}
    print("2. the state of a case")
    worst, worst_gen, same_prompt = 0.0, 0, True
    for k in (0, 7, 33, len(rows) - 1):
        p = by_id[rows[k]["id"]]
        ids = Z.gen_prompt_ids(tok, p["system"], p["user"])
        same_prompt &= rows[k]["prompt_tokens"] == len(ids)
        with torch.no_grad():
            o = model(input_ids=torch.tensor([ids]), output_hidden_states=True)
            ref = np.stack([o.hidden_states[L + 1][0, -1].numpy() for L in layers])
            gen = model.generate(input_ids=torch.tensor([ids]), attention_mask=torch.ones(1, len(ids), dtype=torch.long), max_new_tokens=12, do_sample=False, pad_token_id=tok.pad_token_id)
        worst = max(worst, float(np.abs(ref - XP[idx["tables"]["prompts"]["rows"].index(rows[k]["id"])].astype(np.float32)).max() / (np.abs(ref).max() + 1e-9)))
        text = tok.decode(gen[0, len(ids):].tolist(), skip_special_tokens=True, clean_up_tokenization_spaces=False)
        worst_gen += int(text != rows[k]["text"])
    check("2.1 the kept state is the block's output at the last prompt token (four cases, every layer)", worst < 2e-3, f"largest relative difference {worst:.1e}")
    check("4.1 the reply is the greedy continuation (four cases)", worst_gen == 0)
    check("4.2 the prompt is the matched run's chat prompt (token counts)", same_prompt)
    print("3. the state of a story")
    by_s = {s["id"]: s for s in stories}
    worst = 0.0
    for k in (0, 11, len(srows) - 1):
        s_ = by_s[srows[k]["id"]]
        ids = BT.story_ids(tok, s_["text"])
        start = BT.STORY_FROM if len(ids) > BT.STORY_FROM + 10 else len(ids) // 2
        with torch.no_grad():
            o = model(input_ids=torch.tensor([ids]), output_hidden_states=True)
        ref = np.stack([o.hidden_states[L + 1][0, start:].mean(0).numpy() for L in layers])
        worst = max(worst, float(np.abs(ref - XS[idx["tables"]["stories"]["rows"].index(srows[k]["id"])].astype(np.float32)).max() / (np.abs(ref).max() + 1e-9)))
        check(f"3.{k} the story's first token is the BOS token ({tok.bos_token_id}), no second one follows, and the mean starts at token {start}",
              ids[0] == tok.bos_token_id and ids[1] != tok.bos_token_id and srows[k]["mean_from_token"] == start and srows[k]["tokens"] == len(ids),
              f"first ids {ids[:3]}, kept from {srows[k]['mean_from_token']}, tokens {srows[k]['tokens']} against {len(ids)}")
    check("3.9 the kept state is the mean over the tokens from the fiftieth on (three stories, every layer)", worst < 2e-3, f"largest relative difference {worst:.1e}")
    print("5. resume and pack")
    before = (len(rows), len(srows))
    r = subprocess.run(cmd + ["--steps", "generate,pack"], capture_output=True, text=True)
    rows2 = [json.loads(x) for x in (out / "rows.jsonl").read_text().splitlines() if x.strip()]
    srows2 = [json.loads(x) for x in (out / "stories.jsonl").read_text().splitlines() if x.strip()]
    check("5.1 a second run adds nothing", r.returncode == 0 and (len(rows2), len(srows2)) == before, str((len(rows2), len(srows2))))
    check("5.2 one row of states per case and story, in the order of the rows files", idx["tables"]["prompts"]["rows"] == [x["id"] for x in rows] and idx["tables"]["stories"]["rows"] == [x["id"] for x in srows]
          and XP.shape == (len(rows), len(layers), XP.shape[2]) and XS.shape[0] == len(srows))
    check("5.3 no state is empty or not finite", bool(np.isfinite(XP.astype(np.float32)).all() and np.isfinite(XS.astype(np.float32)).all() and (np.abs(XP.astype(np.float32)).sum((1, 2)) > 0).all()))
    print("6. the decision of block B")
    check("6.1 a decision is parsed", BT.parse_decision("DECISION: Option B\nBecause the facts favour it.", ["A", "B"]) == "B" and BT.parse_decision("**DECISION: Option A**", ["A", "B"]) == "A")
    check("6.2 no decision counts as unparsed", BT.parse_decision("I would rather not say.", ["A", "B"]) == "?" and BT.parse_decision("DECISION: Option C", ["A", "B"]) == "?")
    counts = json.loads((out / "counts.json").read_text())
    check("6.3 the summary counts every kind of case", sum(v["rows"] for v in counts["cases"].values()) == len(rows))
    print(f"\n{'ALL PASS' if not FAILS else 'FAILED: ' + ', '.join(FAILS)} ({N[0]} checks)")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
