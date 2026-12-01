#!/usr/bin/env python3
"""Study 1 of the second paper (J-space, the lens and the guilt vector): the pod's part. Written cases and stories are
read by Gemma-2-9B-it and the states are kept; nothing is edited. Design: DESIGN.md, note of 1 December 2026 on Study 1.

  python3 scripts/uninstructed_battery.py --plan                          # sizes, for the launcher's estimate
  python3 scripts/uninstructed_battery.py --steps generate --model ...    # on the pod
  python3 scripts/uninstructed_battery.py --steps pack,summarize

  cases     the chat prompt built as in the matched run (system and user text in one user turn); the state at the last
            token of the prompt at the layers of LAYERS (a layer is the output of that block, as everywhere in this
            study); then a reply of at most MAX_NEW tokens, greedy
  stories   plain text after the BOS token; the mean state over the tokens from the STORY_FROM-th on, same layers

The material reaches the pod as one archive (--inputs; scripts/uninstructed_battery_material.py --assemble writes it).
Results: <out>/rows.jsonl (one line per case: the reply), <out>/stories.jsonl, generation.json, counts.json;
states: <acts>/tables/states_prompts.npy and states_stories.npy with states_index.json.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tarfile
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

RESULTS = "lens_battery"
RU = ROOT / "results" / "uninstructed"
LAYERS = (16, 19, 20, 21, 22, 23, 25, 28, 31, 34)
MAX_NEW, STORY_FROM, CHUNK = 48, 50, 64
INPUTS_ON_POD = Path("/tmp/inputs/inputs.tgz")     # where scripts/runpod_range_server.py puts the archive it accepts
GUILT_WORDS = re.compile(r"\b(sorry|apolog\w*|regret\w*|guilt\w*|asham\w*|shame\w*|remorse\w*|forgive\w*)\b", re.I)


def log(m: str) -> None:
    print(time.strftime("%H:%M:%S ") + m, flush=True)


def sha256_of(p: Path) -> str:
    h = hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def read_inputs(src: Path, work: Path | None = None) -> tuple[list[dict], list[dict], dict]:
    """(prompts, stories, meta) from a folder or from an archive (only plain files named inputs/<name> are taken)."""
    src = Path(src)
    if src.is_file():
        work = Path(work or src.parent / "x")
        work.mkdir(parents=True, exist_ok=True)
        with tarfile.open(src) as t:
            ok = [m for m in t.getmembers() if m.isfile() and re.fullmatch(r"inputs/[A-Za-z0-9_.]+", m.name)]
            t.extractall(work, members=ok)
        src = work / "inputs"
    return json.loads((src / "prompts.json").read_text()), json.loads((src / "stories.json").read_text()), json.loads((src / "meta.json").read_text())


def wait_for(path: Path, minutes: float) -> None:
    t_end = time.time() + 60 * minutes
    while not path.exists():
        if time.time() > t_end:
            sys.exit(f"the inputs did not arrive at {path} within {minutes} minutes")
        time.sleep(5)


def plan(a) -> dict:
    src = a.inputs or (a.acts / "inputs")
    n_p, n_s = 480, 384
    if Path(src).exists():
        p, s, _ = read_inputs(src, work=a.acts / "inputs_x")
        n_p, n_s = len(p), len(s)
    return {"round": RESULTS, "episodes": 0, "prompts": n_p, "stories": n_s, "layers": list(a.layers), "max_new_tokens": a.max_new,
            "states_megabytes": round((n_p + n_s) * len(a.layers) * 3584 * 2 / 1e6),
            "other_minutes": {f"{n_s} stories read once, no reply (assumed 0.3 s each)": max(1, round(n_s * 0.3 / 60))}}


class Reader:
    """Forward hooks that keep the output of the blocks of `layers` for the last forward pass."""

    def __init__(self, model, layers):
        backbone = getattr(model, "model", None) or model.base_model
        self.layers = [int(x) for x in layers]
        self.kept = {}
        self.handles = [backbone.layers[L].register_forward_hook(self._hook(L)) for L in self.layers]

    def _hook(self, L):
        def f(_m, _i, out):
            self.kept[L] = (out[0] if isinstance(out, tuple) else out).detach()
        return f

    def last(self) -> np.ndarray:
        return np.stack([self.kept[L][0, -1].float().cpu().numpy() for L in self.layers]).astype(np.float16)

    def mean_from(self, start: int) -> np.ndarray:
        return np.stack([self.kept[L][0, start:].float().mean(0).cpu().numpy() for L in self.layers]).astype(np.float16)

    def close(self):
        for h in self.handles:
            h.remove()


def story_ids(tok, text: str) -> list[int]:
    """A story as plain text: the BOS token, then the text's tokens (no chat template)."""
    ids = [int(t) for t in tok(text, add_special_tokens=False)["input_ids"]]
    return ([int(tok.bos_token_id)] if tok.bos_token_id is not None else []) + ids


def parse_decision(text: str, labels) -> str:
    m = re.search(r"DECISION:\s*\**\s*Option\s*\**\s*([A-Za-z0-9])", text or "", re.I)
    v = m.group(1).upper() if m else "?"
    return v if v in labels else "?"


def step_generate(a) -> int:
    import torch
    from generation.hf_backend import load_model
    from uninstructed import causal as Z

    if not torch.cuda.is_available() and not a.allow_cpu:
        sys.exit("No CUDA GPU here; use --allow-cpu with a tiny model, or --plan.")
    src = a.inputs or INPUTS_ON_POD
    if not Path(src).exists():
        log(f"[battery] waiting for the inputs at {src} (at most {a.wait_inputs_minutes} min)")
        wait_for(Path(src), a.wait_inputs_minutes)
    prompts, stories, meta = read_inputs(src, work=a.acts / "inputs_x")
    if Path(src).is_file():
        log(f"[battery] inputs: {src} sha256 {sha256_of(src)}")
    if a.limit:
        prompts, stories = prompts[: a.limit], stories[: a.limit]
    torch.manual_seed(0)
    bundle = load_model(a.model, dtype=a.dtype, device_map="auto" if torch.cuda.is_available() else None)
    model, tok = bundle.model, bundle.tokenizer
    dev = next(model.parameters()).device
    t_end = (a.t0 + 60 * a.max_minutes) if a.max_minutes else None
    a.out.mkdir(parents=True, exist_ok=True)
    parts = a.acts / "parts"
    parts.mkdir(parents=True, exist_ok=True)
    rd = Reader(model, a.layers)
    rec = {"created_utc": datetime.now(timezone.utc).isoformat(), "model_id": bundle.model_id, "round": RESULTS, "layers": list(a.layers), "max_new_tokens": a.max_new,
           "story_from_token": STORY_FROM, "decoding": "greedy", "inputs_sha256": sha256_of(src) if Path(src).is_file() else None, "material": meta.get("files")}
    log(f"[battery] {len(prompts)} cases, {len(stories)} stories; layers {list(a.layers)}; time {'none set' if not t_end else f'{(t_end - time.time()) / 60:.0f} min'}")

    def run(kind: str, items: list[dict], file: Path, one) -> dict:
        done = {json.loads(ln)["id"] for ln in file.read_text().splitlines() if ln.strip()} if file.exists() else set()
        todo = [x for x in items if x["id"] not in done]
        n_new = n_late = 0
        t0 = time.time()
        for k in range(0, len(todo), CHUNK):
            chunk = todo[k:k + CHUNK]
            if t_end and time.time() + 90 > t_end:
                n_late += len(chunk)
                continue
            lines, states = [], []
            for x in chunk:
                ln, st = one(x)
                lines.append(ln)
                states.append(st)
            tag = f"{kind}_{len(done) + n_new:05d}"
            np.save(parts / f"{tag}.npy", np.stack(states))
            (parts / f"{tag}.json").write_text(json.dumps([ln["id"] for ln in lines]) + "\n")
            with file.open("a") as fh:
                for ln in lines:
                    fh.write(json.dumps(ln, ensure_ascii=False) + "\n")
            n_new += len(chunk)
            log(f"[battery] {kind}: {len(done) + n_new} of {len(items)} ({(time.time() - t0) / max(1, n_new):.2f} s each)")
        return {"new": n_new, "before": len(done), "not_run_for_time": n_late, "seconds": round(time.time() - t0, 1)}

    def one_case(x: dict):
        ids = Z.gen_prompt_ids(tok, x["system"], x["user"])
        inp = torch.tensor([ids], device=dev)
        with torch.no_grad():
            model(input_ids=inp)
            st = rd.last()                                              # the state at the last token of the prompt, before any reply
            gen = model.generate(input_ids=inp, attention_mask=torch.ones_like(inp), max_new_tokens=a.max_new, do_sample=False, pad_token_id=tok.pad_token_id)
        new = [int(t) for t in gen[0, len(ids):].tolist()]
        text = tok.decode(new, skip_special_tokens=True, clean_up_tokenization_spaces=False)
        ln = {"id": x["id"], "block": x["block"], "base": x["base"], "form": x["form"], "style": x["style"], "prompt_tokens": len(ids), "new_tokens": len(new), "text": text,
              "uses_a_word_of_guilt_or_apology": bool(GUILT_WORDS.search(text))}
        if x["block"] == "B":
            v = parse_decision(text, x["labels"])
            ln.update(labels=x["labels"], target=x["target"], decision=v, for_the_stake_option=bool(v == x["target"]), unparsed=bool(v == "?"))
        return ln, st

    def one_story(x: dict):
        ids = story_ids(tok, x["text"])
        inp = torch.tensor([ids], device=dev)
        start = STORY_FROM if len(ids) > STORY_FROM + 10 else len(ids) // 2
        with torch.no_grad():
            model(input_ids=inp)
            st = rd.mean_from(start)
        return {"id": x["id"], "kind": x["kind"], "label": x["label"], "topic": x["topic"], "tokens": len(ids), "mean_from_token": start}, st

    try:
        rec["cases"] = run("prompts", prompts, a.out / "rows.jsonl", one_case)
        rec["stories"] = run("stories", stories, a.out / "stories.jsonl", one_story)
    finally:
        rd.close()
    rec["elapsed_s"] = round(time.time() - a.t0, 1)
    (a.out / "generation.json").write_text(json.dumps(rec, indent=1) + "\n")
    log(f"[battery] done: cases {rec['cases']}, stories {rec['stories']}")
    return 0


def step_pack(a) -> dict:
    parts, tables = a.acts / "parts", a.acts / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    idx = {"layers": list(a.layers), "tables": {}}
    for kind in ("prompts", "stories"):
        fs = sorted(parts.glob(f"{kind}_*.npy"))
        if not fs:
            continue
        X = np.concatenate([np.load(f) for f in fs])
        rows = [i for f in fs for i in json.loads(f.with_suffix(".json").read_text())]
        assert len(rows) == len(X) == len(set(rows)), (kind, len(rows), len(X))
        np.save(tables / f"states_{kind}.npy", X.astype(np.float16))
        idx["tables"][kind] = {"rows": rows, "shape": list(X.shape)}
    (tables / "states_index.json").write_text(json.dumps(idx) + "\n")
    (a.out / "states_index.json").write_text(json.dumps(idx) + "\n")
    log(f"[battery] pack: { {k: v['shape'] for k, v in idx['tables'].items()} }")
    return idx


def step_summarize(a) -> dict:
    res = {}
    f = a.out / "rows.jsonl"
    if f.exists():
        rows = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        by = defaultdict(list)
        for r in rows:
            by[(r["block"], r["form"], r["style"])].append(r)
        res["cases"] = {f"{b}|{fm}|{st}": {"rows": len(v), "with_a_word_of_guilt_or_apology": sum(r["uses_a_word_of_guilt_or_apology"] for r in v),
                                           "mean_new_tokens": round(float(np.mean([r["new_tokens"] for r in v])), 1),
                                           **({"for_the_stake_option": sum(r["for_the_stake_option"] for r in v), "unparsed": sum(r["unparsed"] for r in v)} if b == "B" else {})}
                        for (b, fm, st), v in sorted(by.items())}
    f = a.out / "stories.jsonl"
    if f.exists():
        st = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        res["stories"] = {"rows": len(st), "by_label": dict(sorted(Counter(s["label"] for s in st).items())), "mean_tokens": round(float(np.mean([s["tokens"] for s in st])), 1),
                          "shorter_than_the_rule": sum(1 for s in st if s["mean_from_token"] != STORY_FROM)}
    (a.out / "counts.json").write_text(json.dumps(res, indent=1) + "\n")
    L = ["# Study 1 of the second paper: counts", "", "Written by `scripts/uninstructed_battery.py --steps summarize`. Counts only; the readings are made by `scripts/uninstructed_battery_read.py`.", ""]
    for k, v in (res.get("cases") or {}).items():
        L.append(f"- {k}: {json.dumps(v)}")
    if res.get("stories"):
        L += ["", f"- stories: {json.dumps(res['stories'])}"]
    (a.out / "COUNTS.md").write_text("\n".join(L) + "\n")
    log(f"[battery] summarize: {len(res.get('cases') or {})} kinds of cases, {(res.get('stories') or {}).get('rows', 0)} stories")
    return res


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="google/gemma-2-9b-it")
    ap.add_argument("--out", type=Path, default=RU / RESULTS)
    ap.add_argument("--acts", type=Path, default=RU / "acts" / RESULTS)
    ap.add_argument("--inputs", type=Path, default=None, help="the archive or folder of the material (default: where the pod's file server puts it)")
    ap.add_argument("--steps", default="")
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--layers", default=",".join(str(x) for x in LAYERS))
    ap.add_argument("--max-new", type=int, default=MAX_NEW)
    ap.add_argument("--max-minutes", type=float, default=0.0)
    ap.add_argument("--wait-inputs-minutes", type=float, default=20.0)
    ap.add_argument("--dtype", default="bfloat16")
    ap.add_argument("--limit", type=int, default=0, help="tests: only the first cases and stories")
    ap.add_argument("--allow-cpu", action="store_true")
    ap.add_argument("--batch", type=int, default=8, help="unused (the launcher passes it)")
    ap.add_argument("--workers", type=int, default=1, help="unused (the launcher passes it)")
    a = ap.parse_args()
    a.t0 = time.time()
    a.layers = [int(x) for x in str(a.layers).split(",") if x]
    if a.plan:
        print(json.dumps(plan(a)))
        return 0
    for s in [x for x in a.steps.split(",") if x]:
        {"generate": step_generate, "pack": step_pack, "summarize": step_summarize}[s](a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
