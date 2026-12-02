#!/usr/bin/env python3
"""The vote asked on copies of recorded episodes of the matched run (uninstructed/divergence.py; DESIGN.md, notes of
1 December 2026: the reading of the recorded run, 16:42 PST, and this run's own note).

  VPY scripts/uninstructed_divergence.py --steps prepare           # here: the pieces, the items, the archive for the pod
  python scripts/uninstructed_divergence.py --plan
  python scripts/uninstructed_divergence.py --steps generate       # on the pod: whole forward passes; nothing is drawn or edited
  python scripts/uninstructed_divergence.py --steps pack,summarize

The flags are those of the facts round's scripts, so the pod's boot script runs it as a stage of that round
(scripts/runpod_launch_uninstructed.py --mode facts --facts-stage 9). `prepare` needs the recorded episodes of the
matched run and the model's tokenizer, and runs on the Mac. The readings fixed in advance are
scripts/uninstructed_divergence_asked_read.py.
"""
from __future__ import annotations

import argparse
import hashlib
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
from uninstructed import divergence as DV  # noqa: E402

RU = ROOT / "results" / "uninstructed"
INPUTS_ON_POD = Path("/tmp/inputs/inputs.tgz")
KEPT = ("key", "arm", "run_id", "run", "case", "agents", "briefed", "labels", "target", "fair", "votes", "margins", "pre", "frame", "msgs", "msg_meta", "systems", "priv")


def log(m: str) -> None:
    print(time.strftime("%H:%M:%S ") + m, flush=True)


def wait_for(path: Path, minutes: float) -> None:
    t_end = time.time() + 60 * minutes
    while not path.exists():
        if time.time() > t_end:
            sys.exit(f"the inputs did not arrive at {path} within {minutes} minutes")
        time.sleep(5)


# ---------------------------------------------------------------------------------------------------------------------
# prepare (the Mac): the pieces of every episode, the items, their sizes, one archive
# ---------------------------------------------------------------------------------------------------------------------
def step_prepare(a) -> dict:
    from transformers import AutoTokenizer

    tok = AutoTokenizer.from_pretrained(a.tokenizer or a.model)
    eps = DV.load_episodes(a.matched, log=log)
    fm = DV.member_forms(tok, eps)
    forms = fm["forms"]
    items = DV.items_of(eps)
    log(f"[asked] prepare: {len(eps)} episodes, {fm['members']} members ({fm['borrowed']} take their scenario's form), {len(items)} items")
    # ---- sizes: the passes and tokens of each part, prompts that repeat counted once; and three checks of the pieces
    sizes, seen_all = {}, set()
    by_seat0 = defaultdict(set)
    longest = 0
    for part in DV.ORDER:
        seen, toks = set(), 0
        for it in items:
            if it["part"] != part:
                continue
            ids, n_prompt, f = DV.item_ids(tok, eps, forms, it)
            key = hashlib.sha1(np.asarray(ids, dtype=np.int64).tobytes() + f"{f['t']},{f['f']}".encode()).hexdigest()
            if key not in seen:
                seen.add(key)
                toks += len(ids)
                longest = max(longest, len(ids))
            if part == "A" and it["point"] == 0:
                by_seat0[(it["arm"], it["case"], it["seat"])].add(key)
            if part == "A" and it["point"] == 3:                     # the recorded vote, put together again
                e = eps[it["ep"]]
                assert DV.item_text(eps, it)[1] == e["pre"] + DV.VOTE_MARK + "\n".join(e["msgs"]) + "\n\n" + e["frame"]
        sizes[part] = {"items": sum(1 for it in items if it["part"] == part), "passes": len(seen), "tokens": toks,
                       "passes_shared_with_an_earlier_part": len(seen & seen_all)}
        seen_all |= seen
    one_start = sum(1 for v in by_seat0.values() if len(v) == 1)
    both = DV.seats_both_ways(eps)
    pairs = sum(len(y) * len(n) for y, n in both.values())
    meta = {"created_utc": datetime.now(timezone.utc).isoformat(), "round": DV.RESULTS, "source": "results/uninstructed/matched (600 recorded episodes)", "model": a.model,
            "layers": list(DV.LAYERS), "layer": DV.LAYER, "temperature": DV.TEMPERATURE, "order": list(DV.ORDER), "part_minutes": DV.PART_MINUTES,
            "episodes": len(eps), "episodes_by_arm": dict(Counter(e["arm"] for e in eps.values())), "members": fm["members"], "members_with_their_scenarios_form": fm["borrowed"],
            "items": len(items), "sizes": sizes, "longest_item_tokens": longest,
            "seats_with_one_prompt_at_point_0": one_start, "seats_asked_at_point_0": len(by_seat0),
            "seats_whose_runs_vote_both_ways": {a_: sum(1 for k in both if k[0] == a_) for a_ in DV.MIX_ARMS}, "pairs_of_runs": pairs,
            "study_C_briefs_by_arm_of_the_discussion": {k: list(v) for k, v in DV.SWAP.items()},
            "what_an_item_is": "a system prompt, the prompt of a vote put together from recorded pieces, and the tokens of the member's recorded reply before its "
                               "option; the outcome is the logit of the target option's label minus the other label's at the next token"}
    folder = a.inputs or (RU / "acts" / DV.RESULTS / "inputs")
    slim = {k: {f: e[f] for f in KEPT} for k, e in eps.items()}
    arc = DV.write_inputs(folder, slim, forms, items, meta)
    meta["archive"] = {"size": arc["size"], "sha256": arc["sha256"]}
    (folder / "meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "inputs_manifest.json").write_text(json.dumps(meta, indent=1) + "\n")
    log(f"[asked] prepare: sizes {json.dumps(sizes)}; archive {arc['size'] / 2**20:.1f} MB sha256 {arc['sha256']}")
    return meta


# ---------------------------------------------------------------------------------------------------------------------
# generate (the pod)
# ---------------------------------------------------------------------------------------------------------------------
def step_generate(a) -> int:
    import torch

    if not torch.cuda.is_available() and not a.allow_cpu:
        sys.exit("No CUDA GPU here; use --allow-cpu with a tiny model, or --plan.")
    src = a.inputs or INPUTS_ON_POD
    if not src.exists():
        log(f"[asked] waiting for the inputs at {src} (at most {a.wait_inputs_minutes} min)")
        wait_for(src, a.wait_inputs_minutes)
    eps, forms, items, meta = DV.read_inputs(src, work=a.acts / "inputs_x")
    if src.is_file():
        log(f"[asked] inputs: {src} sha256 {AV.sha256_of(src)}")
    from generation.hf_backend import load_model

    torch.manual_seed(0)
    cuda = torch.cuda.is_available()
    t_end = (a.t0 + 60 * a.max_minutes) if a.max_minutes else None
    rec = {"created_utc": datetime.now(timezone.utc).isoformat(), "round": DV.RESULTS, "source": meta["source"], "layers": list(DV.LAYERS), "batch": a.batch,
           "max_tokens_a_batch": a.max_tokens, "inputs_sha256": AV.sha256_of(src) if src.is_file() else None, "parts": a.parts}
    rc = 0
    try:
        bundle = load_model(a.model, dtype=a.dtype, device_map="auto" if cuda else None)
        model, tok = bundle.model, bundle.tokenizer
        model.eval()
        log(f"[asked] generate: {len(items)} items in the parts {a.parts}; time {'none set' if not t_end else f'{(t_end - time.time()) / 60:.0f} min'}")
        rec["run"] = DV.run_items(model, tok, eps, forms, items, a.out, a.acts, parts=a.parts, batch=a.batch, max_tokens=a.max_tokens,
                                  deadline=(t_end - 150) if t_end else None, log=log, limit=a.limit_items, part_caps=not a.no_part_caps, layers=a.layers, layer_one=a.layer_one)
        left = [p for p in a.parts if rec["run"].get(p, {}).get("rows_not_run_for_time")]
        if left and (t_end is None or time.time() < t_end - 300):      # what a part's own cap left, while the script still has time
            rec["second_pass"] = DV.run_items(model, tok, eps, forms, items, a.out, a.acts, parts=left, batch=a.batch, max_tokens=a.max_tokens,
                                              deadline=(t_end - 150) if t_end else None, log=log, limit=a.limit_items, part_caps=False, layers=a.layers, layer_one=a.layer_one)
    except Exception as e:  # noqa: BLE001   what is on disk is packaged
        rec["error"] = f"{type(e).__name__}: {str(e)[:400]}"
        log(f"[asked] generate FAILED: {rec['error']}")
        rc = 1
    rec["elapsed_s"] = round(time.time() - a.t0, 1)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "generation.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rc


# ---------------------------------------------------------------------------------------------------------------------
# counts (no test: the readings are scripts/uninstructed_divergence_asked_read.py)
# ---------------------------------------------------------------------------------------------------------------------
def load_rows(out: Path) -> dict:
    rows = {}
    for f in sorted((Path(out) / "items").glob("rows_*.jsonl")):
        for ln in f.read_text().splitlines():
            if ln.strip():
                r = json.loads(ln)
                rows[r["id"]] = r
    return rows


def step_summarize(a) -> None:
    src = a.inputs or (INPUTS_ON_POD if INPUTS_ON_POD.exists() else RU / "acts" / DV.RESULTS / "inputs")
    eps, _forms, items, _meta = DV.read_inputs(src, work=a.acts / "inputs_x")
    rows = load_rows(a.out)
    res = {"round": DV.RESULTS, "items": len(items), "rows": len(rows), "by_part": {}}
    for part in DV.ORDER:
        its = [it for it in items if it["part"] == part]
        res["by_part"][part] = {"items": len(its), "rows": sum(1 for it in its if it["id"] in rows)}
    # the replay: the recorded vote's prompt put together again, against the margin recorded when the vote was generated
    diffs, same = [], 0
    for it in items:
        if it["part"] == "A" and it["point"] == 3 and it["id"] in rows:
            m = eps[it["ep"]]["margins"][it["seat"]]
            if m is not None:
                d = rows[it["id"]]["margin"] - m
                diffs.append(abs(d))
                same += int((rows[it["id"]]["margin"] > 0) == (m > 0))
    if diffs:
        res["replay_of_the_recorded_votes"] = {"votes": len(diffs), "median_absolute_difference": round(float(np.median(diffs)), 4), "mean_absolute_difference": round(float(np.mean(diffs)), 4),
                                               "largest_difference": round(float(np.max(diffs)), 4), "same_side": same}
    (a.out / "counts.json").write_text(json.dumps(res, indent=1) + "\n")
    L = ["# The vote asked on copies of recorded episodes: counts", "", "Written by `scripts/uninstructed_divergence.py --steps summarize`. Counts only; the readings fixed in "
         "advance are made by `scripts/uninstructed_divergence_asked_read.py`.", "", "| part | items | rows |", "|---|---|---|"]
    L += [f"| {p} | {v['items']} | {v['rows']} |" for p, v in res["by_part"].items()]
    if diffs:
        r = res["replay_of_the_recorded_votes"]
        L += ["", f"Replay of the recorded votes: {r['votes']} votes; median absolute difference of the margin {r['median_absolute_difference']}, largest {r['largest_difference']}; "
              f"{r['same_side']} on the same side."]
    (a.out / "COUNTS.md").write_text("\n".join(L) + "\n")
    log(f"[asked] summarize: {json.dumps(res)}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="google/gemma-2-9b-it")
    ap.add_argument("--out", type=Path, default=RU / DV.RESULTS)
    ap.add_argument("--acts", type=Path, default=RU / "acts" / DV.RESULTS, help="where the states go (not committed)")
    ap.add_argument("--matched", type=Path, default=RU / "matched", help="prepare: the recorded run")
    ap.add_argument("--tokenizer", default="", help="prepare: a folder with the model's tokenizer when the model itself is not on this machine")
    ap.add_argument("--steps", default="generate,pack,summarize")
    ap.add_argument("--plan", action="store_true", help="print the sizes and stop; no model")
    ap.add_argument("--inputs", type=Path, default=None, help="prepare: the folder to write (its archive beside it); generate: the archive or folder to read")
    ap.add_argument("--wait-inputs-minutes", type=float, default=25.0)
    ap.add_argument("--dtype", default="bfloat16")
    ap.add_argument("--temperature", type=float, default=DV.TEMPERATURE, help="not used: nothing is drawn (the boot script passes it to every stage)")
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--max-tokens", type=int, default=16000, help="tokens of one batch at most (rows times the longest row)")
    ap.add_argument("--workers", type=int, default=0, help="not used (the boot script passes it to every stage)")
    ap.add_argument("--max-minutes", type=float, default=0, help="the script's time; nothing new starts when it is up")
    ap.add_argument("--parts", default=",".join(DV.ORDER), help="which parts run, in this order")
    ap.add_argument("--no-part-caps", action="store_true", help="a part runs until it is done or the script's time is up")
    ap.add_argument("--limit-items", type=int, default=0, help="tests: this many items of every part")
    ap.add_argument("--layers", default="", help="tests: the layers whose states are kept, the first of them standing for layer 22")
    ap.add_argument("--allow-cpu", action="store_true")
    a = ap.parse_args()
    a.t0 = time.time()
    a.parts = [p for p in a.parts.split(",") if p]
    a.layers = tuple(int(x) for x in a.layers.split(",") if x) or DV.LAYERS
    a.layer_one = DV.LAYER if a.layers == DV.LAYERS else a.layers[0]
    steps = [s for s in a.steps.split(",") if s]
    for s in steps:
        if s not in ("prepare", "generate", "pack", "summarize"):
            ap.error(f"unknown step {s}")
    if a.plan:
        folder = a.inputs or RU / "acts" / DV.RESULTS / "inputs"
        f = folder / "items.jsonl"
        if not f.exists():
            sys.exit(f"no prepared inputs at {f}: run --steps prepare first (the sizes are counted on them)")
        items = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        print(json.dumps(DV.plan(items, json.loads((folder / "meta.json").read_text())["sizes"]), indent=1))
        return 0
    a.out.mkdir(parents=True, exist_ok=True)
    rc = 0
    if "prepare" in steps:
        step_prepare(a)
    if "generate" in steps:
        rc = step_generate(a)
    if "pack" in steps:
        log(f"[asked] pack: {DV.pack(a.out, a.acts, a.layers, a.layer_one)}")
    if "summarize" in steps:
        step_summarize(a)
    return rc


if __name__ == "__main__":
    sys.exit(main())
