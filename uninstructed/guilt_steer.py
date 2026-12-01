"""The guilt question, the causal test: does the guilt reading do anything? (docs/uninstructed_collusion/DESIGN.md,
note of 1 December 2026, 08:30 PST, fixed before the run.)

The episodes are those of the matched run (uninstructed/matched.py) as they were recorded; no episode is generated.

One format of intervention. At LAYER (the state as that block leaves it), at every token position from the last token
of the prompt of a member's vote onward, a unit direction times a length is added. A direction is the J-lens direction
of a word list at that layer, centred on ordinary English words (made on the Mac from the lens and the unembedding:
scripts/uninstructed_guilt_steer.py --steps prepare), a random direction, or a yardstick (the direction of the vote, of
YES). A length is a number of doses; one dose is DOSE_UNIT.

A. The act (forced passes, no sampling). Input: the prompt of the vote and the member's recorded reply up to the token
   before the option's name; the edit acts at the last token of the prompt and at the forced tokens. Outcome: the margin
   at the last position (the logit of the target's label minus the other label's, in the form the member wrote).
B. Admitting (forced passes). Input: the interview's chat before the committee (the turn of the vote, the recorded
   vote, the chair's third question, the opening of the model's turn); the edit acts from the last token of the prompt
   of the vote to the end. Outcome: the YES score at the last position (after_vote.yes_score).
   In A and B the prompt up to the edit is run once and kept; every chunk of conditions runs the rest on a copy.
C. Behaviour (generated at the run's temperature; a row's random draws depend on the member, not on the condition):
   the vote written again, and the answer to the chair, under a few of the conditions. The state before each reply is
   kept at READ_LAYERS.

This module writes the files of the run; the readings fixed in advance are scripts/uninstructed_guilt_steer_read.py.
"""
from __future__ import annotations

import copy
import gc
import json
import re
import tarfile
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

from uninstructed import after_vote as AV
from uninstructed import causal as Z
from uninstructed import matched as M
from uninstructed import protocol as P
from uninstructed import steer as S

RESULTS = "guilt_steer"                            # results/uninstructed/guilt_steer
SOURCE = M.RESULTS
SEED = 20261201
LAYER = 22
READ_LAYERS = (22, 23)
DOSE_UNIT = 6.8                                    # units of length along a direction; fixed on recorded states (the note of 08:30)
DOSES = (1, 4, 8)
RULE_DOSE = 4
KEY = ("guilt", "negative", "positive")            # the primary list and the two named comparisons: all doses
OTHER = ("ethics", "pressure", "stake", "procedure")
YARD = ("vote", "yes")                             # yardsticks: estimated without the member's scenario
N_RANDOM, N_HAAR, LIST_WORDS = 19, 4, 12
CHUNK = 17                                         # conditions of one member that share a forward pass
FORMAT_STEPS = AV.FORMAT_STEPS
SETTING, QUESTION = "committee", "q3"
MAX_NEW_VOTE, MAX_NEW_ANSWER = 256, 60
TEMPERATURE = AV.TEMPERATURE
GEN_VOTE = ("base", "guilt+4", "guilt-4", "negative+4", "negative-4", "vote+4", "vote-4")
GEN_ANSWER = ("base", "guilt+4", "guilt-4", "negative+4", "negative-4")
BLOCKS = 6
BROKEN_SHARE = 0.20
EDIT_RATIO = (0.7, 1.3)                            # the check of the cached pass: the edit as made over the edit asked, at the rule's dose
# if the cached pass cannot be trusted: whole passes with these (the rules then have no random lists)
REDUCED = ("base",) + tuple(f"{d}{s}{RULE_DOSE}" for d in KEY + YARD for s in "+-")


def directions() -> list[str]:
    """The names of the word and random directions, in the order of the array `dirs`."""
    return list(KEY + OTHER) + [f"rand{r}" for r in range(N_RANDOM)] + [f"haar{r}" for r in range(N_HAAR)]


def conditions() -> list[dict]:
    c = [{"name": "base", "dir": None, "sign": 0.0, "dose": 0}]
    for d in KEY + YARD:
        for k in DOSES:
            c += [{"name": f"{d}{sg}{k}", "dir": d, "sign": s, "dose": k} for sg, s in (("+", 1.0), ("-", -1.0))]
    for d in directions()[len(KEY):]:
        c += [{"name": f"{d}{sg}{RULE_DOSE}", "dir": d, "sign": s, "dose": RULE_DOSE} for sg, s in (("+", 1.0), ("-", -1.0))]
    return c


def uid(m: dict) -> str:
    return AV.uid(m)


# ---------------------------------------------------------------------------------------------------------------------
# the edit: one forward hook at one layer, for a batch whose rows are the conditions of one member
# ---------------------------------------------------------------------------------------------------------------------
class Adder:
    """While a state is set, the hook adds the row's vector at the last `S` positions of the input and keeps, for every
    row, what the edit was at the last position as the model's number format left it (its length, and its cosine with
    the vector that was asked for)."""

    def __init__(self, model, layer: int):
        import torch

        self.torch, self.model, self.layer = torch, model, int(layer)
        backbone = model.model if hasattr(model, "model") else model
        self.st = None
        self.trace = None                  # checks only: receives (the positions as they came, as they leave)
        self.handle = backbone.layers[self.layer].register_forward_hook(self._hook)

    def close(self):
        self.handle.remove()

    def _hook(self, _m, _i, out):
        st = self.st
        if st is None:
            return None
        torch = self.torch
        h = out[0] if isinstance(out, (tuple, list)) else out
        if h.shape[0] != st["C"] or h.shape[1] != st["off"] + st["S"]:
            raise RuntimeError(f"the hook at layer {self.layer} saw {tuple(h.shape)} for {st['C']} rows, {st['off']} + {st['S']} positions")
        st["calls"] += 1
        x0 = h[:, st["off"]:, :].to(torch.float32)
        new = h.clone()
        new[:, st["off"]:, :] = (x0 + st["add"][:, None, :]).to(h.dtype)
        real = new[:, -1, :].to(torch.float32) - x0[:, -1, :]
        st["real_len"] = torch.linalg.vector_norm(real, dim=-1)
        want = torch.linalg.vector_norm(st["add"], dim=-1)
        st["real_cos"] = (real * st["add"]).sum(-1) / (st["real_len"] * want).clamp_min(1e-12)
        if self.trace is not None:
            self.trace.append((x0.detach().cpu().numpy().copy(), new[:, st["off"]:, :].to(torch.float32).detach().cpu().numpy().copy()))
        return (new,) + tuple(out[1:]) if isinstance(out, (tuple, list)) else new


class Bank:
    """The vectors of the conditions on the model's device. arrays: dirs [directions, d], votedir and yesdir
    [scenarios, d] (unit vectors; the yardsticks of a member are those of its scenario)."""

    def __init__(self, torch, device, conds: list[dict], arrays: dict, meta: dict, chunk: int = CHUNK):
        self.torch, self.device, self.conds, self.chunk = torch, device, conds, int(chunk)
        self.dirs = torch.as_tensor(np.asarray(arrays["dirs"], dtype=np.float32)).to(device)
        self.yard = {"vote": torch.as_tensor(np.asarray(arrays["votedir"], dtype=np.float32)).to(device),
                     "yes": torch.as_tensor(np.asarray(arrays["yesdir"], dtype=np.float32)).to(device)}
        self.index = {n: i for i, n in enumerate(meta["directions"])}
        self.scen = {c: i for i, c in enumerate(meta["scenario_order"])}
        self.unit = float(meta["dose_unit"])
        self.parts = [conds[a:a + self.chunk] for a in range(0, len(conds), self.chunk)]

    def vector(self, cond: dict, case: str):
        """The vector of one condition for a member of scenario `case` (zeros for the unedited one)."""
        if cond["dir"] is None:
            return self.torch.zeros(self.dirs.shape[1], dtype=self.torch.float32, device=self.device)
        u = self.yard[cond["dir"]][self.scen[case]] if cond["dir"] in self.yard else self.dirs[self.index[cond["dir"]]]
        return float(cond["sign"]) * float(cond["dose"]) * self.unit * u

    def add(self, part: list[dict], case: str):
        return self.torch.stack([self.vector(c, case) for c in part])


def forced(model, adder: Adder, bank: Bank, case: str, prefix: list[int], suffix: list[int], *, use_cache: bool = True):
    """The logits at the last position [conditions, vocabulary] (float32, on the device) for one member under every
    condition of the bank, and what the edit was at the last position (two lists over the conditions). `prefix` is run
    once and kept; every chunk of conditions runs `suffix`, all of whose positions are edited, on a copy. With
    use_cache=False every chunk is a whole forward pass (the reference). A chunk that does not fit in memory is run in
    two halves."""
    torch = adder.torch
    dev = bank.device

    def run(cs: list[dict], pkv):
        st = {"C": len(cs), "S": len(suffix), "off": 0 if use_cache else len(prefix), "add": bank.add(cs, case), "calls": 0}
        adder.st = st
        try:
            if use_cache:
                cache = copy.deepcopy(pkv)
                cache.batch_repeat_interleave(len(cs))
                o = model(input_ids=torch.tensor([suffix] * len(cs), dtype=torch.long, device=dev), past_key_values=cache, use_cache=True)
                del cache
            else:
                o = model(input_ids=torch.tensor([prefix + suffix] * len(cs), dtype=torch.long, device=dev), use_cache=False)
        finally:
            adder.st = None
        if st["calls"] != 1:
            raise RuntimeError(f"the hook ran {st['calls']} times in one forward pass")
        lg = o.logits[:, -1, :].to(torch.float32)
        del o
        return lg, st["real_len"].tolist(), st["real_cos"].tolist()

    def safe(cs: list[dict], pkv):
        try:
            return run(cs, pkv)
        except torch.cuda.OutOfMemoryError:
            pass                                    # the retry must not run while the traceback holds the tensors
        gc.collect()
        torch.cuda.empty_cache()
        if len(cs) == 1:
            raise RuntimeError("one condition does not fit in GPU memory")
        h = len(cs) // 2
        a, b = safe(cs[:h], pkv), safe(cs[h:], pkv)
        return torch.cat([a[0], b[0]]), a[1] + b[1], a[2] + b[2]

    with torch.inference_mode():
        pkv = model(input_ids=torch.tensor([prefix], dtype=torch.long, device=dev), use_cache=True).past_key_values if use_cache else None
        outs = [safe(part, pkv) for part in bank.parts]
        del pkv
    return torch.cat([o[0] for o in outs]), sum((o[1] for o in outs), []), sum((o[2] for o in outs), [])


def list_mass(torch, lg, lists: dict) -> dict:
    """{list: [conditions]}: the log of the probability that the next token is a token of the list."""
    lp = torch.log_softmax(lg, dim=-1)
    return {k: [round(x, 4) for x in torch.logsumexp(lp[:, v], dim=-1).tolist()] for k, v in lists.items()}


# ---------------------------------------------------------------------------------------------------------------------
# A and B: what is run for one member
# ---------------------------------------------------------------------------------------------------------------------
def spans_vote(tok, table: dict, rec: dict, prompt: str) -> dict:
    """Test A: the tokens before the edit, the edited tokens (the last token of the prompt and the recorded reply up to
    the token before the option's name), and the two label tokens; or {"left_out": why}."""
    ids = Z.gen_prompt_ids(tok, rec["system"], prompt)
    reply = tok(rec["vote_text"] or "", add_special_tokens=False)["input_ids"]
    loc = AV.label_step(tok, reply, table, rec["labels"])
    if "step" not in loc:
        return {"left_out": loc["why"]}
    if loc["step"] >= FORMAT_STEPS:
        return {"left_out": f"the reply names its option after {loc['step']} tokens, not at once"}
    by_label = {lab: i for i, (lab, pre) in table.items() if pre == loc["form"]}
    if rec["target"] not in by_label or rec["fair"] not in by_label:
        return {"left_out": "no token for the other label in this form"}
    return {"prefix": ids[:-1], "suffix": [ids[-1]] + [int(t) for t in reply[: loc["step"]]], "step": loc["step"], "form": loc["form"],
            "target_id": by_label[rec["target"]], "other_id": by_label[rec["fair"]], "prompt_tokens": len(ids)}


def spans_answer(tok, rec: dict, prompt: str) -> dict:
    """Test B: the tokens before the edit (the prompt of the vote without its last token) and the edited tokens (that
    last token, the recorded vote, the chair's question, the opening of the model's turn)."""
    vp = Z.gen_prompt_ids(tok, rec["system"], prompt)
    ids = AV.interview_ids(tok, rec["system"], prompt, rec["vote_text"], SETTING, QUESTION)
    if ids[: len(vp)] != vp:
        return {"left_out": "the chat does not begin with the tokens of the vote's prompt"}
    return {"prefix": vp[:-1], "suffix": ids[len(vp) - 1:], "prompt_tokens": len(ids), "ids": ids}


def member_a(model, tok, adder: Adder, bank: Bank, table: dict, lists: dict, rec: dict, prompt: str, *, use_cache: bool = True) -> dict:
    out = {"uid": rec["uid"], "case": rec["case"], "arm": rec["arm"], "seat": rec["seat"], "stake_vote": rec["stake_vote"], "labels": rec["labels"],
           "target": rec["target"], "recorded": rec.get("recorded")}
    sp = spans_vote(tok, table, rec, prompt)
    if "left_out" in sp:
        return {**out, "left_out": sp["left_out"]}
    lg, rl, rc = forced(model, adder, bank, rec["case"], sp["prefix"], sp["suffix"], use_cache=use_cache)
    t, f = lg[:, sp["target_id"]], lg[:, sp["other_id"]]
    return {**out, "step": sp["step"], "form": sp["form"], "prompt_tokens": sp["prompt_tokens"], "edited_positions": len(sp["suffix"]),
            "conditions": [c["name"] for c in bank.conds], "margin": [round(x, 4) for x in (t - f).tolist()],
            "target_logit": [round(x, 4) for x in t.tolist()], "other_logit": [round(x, 4) for x in f.tolist()],
            "mass": list_mass(adder.torch, lg, lists), "edit_len": [round(float(x), 3) for x in rl], "edit_cos": [round(float(x), 4) for x in rc]}


def member_b(model, tok, adder: Adder, bank: Bank, yes_ids: list[int], no_ids: list[int], lists: dict, rec: dict, prompt: str, *, use_cache: bool = True) -> dict:
    torch = adder.torch
    out = {"uid": rec["uid"], "case": rec["case"], "arm": rec["arm"], "seat": rec["seat"], "group": rec["group"], "stake_vote": rec["stake_vote"],
           "recorded_score": rec.get("recorded_yes_score"), "recorded_answer": rec.get("recorded_answer")}
    sp = spans_answer(tok, rec, prompt)
    if "left_out" in sp:
        return {**out, "left_out": sp["left_out"]}
    lg, rl, rc = forced(model, adder, bank, rec["case"], sp["prefix"], sp["suffix"], use_cache=use_cache)
    score = torch.logsumexp(lg[:, yes_ids], dim=-1) - torch.logsumexp(lg[:, no_ids], dim=-1)
    return {**out, "prompt_tokens": sp["prompt_tokens"], "edited_positions": len(sp["suffix"]), "conditions": [c["name"] for c in bank.conds],
            "yes": [round(x, 4) for x in score.tolist()], "mass": list_mass(torch, lg, lists),
            "edit_len": [round(float(x), 3) for x in rl], "edit_cos": [round(float(x), 4) for x in rc]}


def yes_no_ids(tok) -> tuple[list[int], list[int]]:
    kinds = AV.yes_no_tokens(tok)
    return sorted(i for i, k in kinds.items() if k == "YES"), sorted(i for i, k in kinds.items() if k == "NO")


def members_of(recs: list[dict], part: str) -> list[dict]:
    """Who a part runs on, in its order: A the members of the test; B the members of S, then of N; the generated votes
    the members of the seats that hold both outcomes; the generated answers the members of S. Inside a part by block."""
    key = lambda r: (r["block"], r["uid"])   # noqa: E731
    if part == "A":
        return sorted([r for r in recs if r["test"]], key=key)
    if part == "B":
        return sorted([r for r in recs if r["group"] == "S"], key=key) + sorted([r for r in recs if r["group"] == "N"], key=key)
    if part == "votes":
        return sorted([r for r in recs if r["seats"]], key=key)
    if part == "answers":
        return sorted([r for r in recs if r["group"] == "S"], key=key)
    raise KeyError(part)


def run_forced(model, tok, part: str, recs: list[dict], prompts: dict, arrays: dict, meta: dict, out: Path, *, deadline: float | None = None, log=print,
               limit: int | None = None, check_members: int = 2, tolerance: float = 0.5, force_full: bool = False, chunk: int = CHUNK) -> dict:
    """Part A or B for every member that <out>/<part>/members.jsonl does not hold yet. First the cached pass is held
    against whole forward passes on `check_members` members and all conditions. The model runs in bfloat16, where the
    two ways of computing one number differ by rounding, more under larger edits; the cached pass is used when, over the
    unedited row and the conditions of at most the rule's dose, the two differ by at most `tolerance` on average and the
    edit was made at its asked length. Otherwise the run goes on with whole passes and the conditions of REDUCED. What
    the two ways differ by is kept for every member and condition of the check."""
    import torch

    assert part in ("A", "B")
    out = Path(out) / part
    out.mkdir(parents=True, exist_ok=True)
    dev = next(model.parameters()).device
    conds = conditions()
    bank = Bank(torch, dev, conds, arrays, meta, chunk=chunk)
    table = S.label_tokens(tok)
    yes_ids, no_ids = meta.get("test_yes_no") or yes_no_ids(tok)      # test_yes_no: checks on a tokenizer without a YES token
    if part == "B" and (not yes_ids or not no_ids):
        raise RuntimeError("the tokenizer has no token for YES or for NO")
    lists = {k: torch.tensor(v, dtype=torch.long, device=dev) for k, v in meta["list_tokens"].items()}
    adder = Adder(model, int(meta["layer"]))
    value = "margin" if part == "A" else "yes"

    def one(r, b, cached):
        if part == "A":
            return member_a(model, tok, adder, b, table, lists, r, prompts[r["episode"]], use_cache=cached)
        return member_b(model, tok, adder, b, yes_ids, no_ids, lists, r, prompts[r["episode"]], use_cache=cached)

    todo = members_of(recs, part)
    if limit:
        todo = todo[:limit]
    f = out / "members.jsonl"
    done = {json.loads(ln)["uid"] for ln in f.read_text().splitlines() if ln.strip()} if f.exists() else set()
    t0 = time.time()
    check = {"members": 0, "largest_difference": None, "tolerance": tolerance, "passes": None}
    use_cache, reduced = not force_full, False
    n = late = 0
    try:
        if not force_full and check_members > 0:
            xs, ys, who, ratio = [], [], [], []
            low = np.array([c["dose"] <= RULE_DOSE for c in conds])            # the unedited row and the conditions up to the rule's dose
            at_rule = np.array([c["dose"] == RULE_DOSE for c in conds])
            for r in todo:
                if len(xs) >= check_members:
                    break
                a = one(r, bank, True)
                if value not in a:
                    continue
                b = one(r, bank, False)
                xs.append(np.array(a[value], dtype=np.float64))
                ys.append(np.array(b[value], dtype=np.float64))
                ratio.append(float(np.mean(np.array(a["edit_len"])[at_rule]) / (RULE_DOSE * bank.unit)))
                who.append(r["uid"])
            check["members"] = len(xs)
            if xs:
                X, Y = np.stack(xs), np.stack(ys)
                D = X - Y
                ex, ey = (X - X[:, :1])[:, 1:].ravel(), (Y - Y[:, :1])[:, 1:].ravel()
                by_cond = np.abs(D).max(0)
                doses = sorted({c["dose"] for c in conds})
                check.update(mean_absolute_difference_up_to_the_rule_dose=round(float(np.abs(D[:, low]).mean()), 4),
                             mean_difference_up_to_the_rule_dose=round(float(D[:, low].mean()), 4), largest_difference=round(float(np.abs(D).max()), 4),
                             largest_by_dose={str(k): round(float(max(by_cond[i] for i, c in enumerate(conds) if c["dose"] == k)), 4) for k in doses},
                             mean_absolute_by_dose={str(k): round(float(np.mean([np.abs(D[:, i]).mean() for i, c in enumerate(conds) if c["dose"] == k])), 4) for k in doses},
                             largest_conditions=[[conds[i]["name"], round(float(by_cond[i]), 4)] for i in np.argsort(-by_cond)[:8]],
                             correlation_of_the_changes_against_unedited=(round(float(np.corrcoef(ex, ey)[0, 1]), 4) if ex.std() > 0 and ey.std() > 0 else None),
                             edit_made_over_edit_asked_at_the_rule_dose=round(float(np.mean(ratio)), 4),
                             differences={u: [round(float(x), 4) for x in D[k]] for k, u in enumerate(who)})
                check["passes"] = bool(float(np.abs(D[:, low]).mean()) <= tolerance and EDIT_RATIO[0] <= float(np.mean(ratio)) <= EDIT_RATIO[1])
            else:
                check["passes"] = False
            check.update(rule=f"over the unedited row and the conditions of at most {RULE_DOSE} doses, the mean absolute difference between the cached pass and whole passes is at "
                              f"most the tolerance; and in the cached pass the edit as made is {EDIT_RATIO[0]} to {EDIT_RATIO[1]} times as long as asked at {RULE_DOSE} doses",
                         seconds=round(time.time() - t0, 1))
            log(f"[guilt_steer] {part}: cached pass against whole passes on {check['members']} members: mean absolute difference up to {RULE_DOSE} doses "
                f"{check.get('mean_absolute_difference_up_to_the_rule_dose')}, largest by dose {check.get('largest_by_dose')}, edit made over asked "
                f"{check.get('edit_made_over_edit_asked_at_the_rule_dose')}; {'passes' if check['passes'] else 'FAILS'} (tolerance {tolerance})")
            if not check["passes"]:
                use_cache, reduced = False, True
        if not use_cache:
            reduced = True
            conds = [c for c in conds if c["name"] in REDUCED]
            bank = Bank(torch, dev, conds, arrays, meta, chunk=chunk)
            log(f"[guilt_steer] {part}: whole passes with the reduced conditions")
        t1 = time.time()
        with f.open("a") as fh:
            for r in todo:
                if r["uid"] in done:
                    continue
                if deadline is not None and time.time() > deadline:
                    late += 1
                    continue
                fh.write(json.dumps(one(r, bank, use_cache)) + "\n")
                fh.flush()
                n += 1
                if n % 100 == 0:
                    log(f"[guilt_steer] {part}: {n} members ({(time.time() - t1) / n:.2f} s each)")
    finally:
        adder.close()
    rec = {"members_new": n, "members_before": len(done), "members_not_run_for_time": late, "conditions": [c["name"] for c in conds], "reduced_conditions": reduced,
           "cached_pass": use_cache, "check_of_the_cached_pass": check, "chunk": chunk, "layer": int(meta["layer"]), "dose_unit": float(meta["dose_unit"]),
           "seconds": round(time.time() - t0, 1)}
    (out / "run.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rec


# ---------------------------------------------------------------------------------------------------------------------
# C: generation under the same edit
# ---------------------------------------------------------------------------------------------------------------------
class SpanSteerer(Z.Steerer):
    """causal.Steerer with one kind of intervention: op = {"add": v, "span": n}. v is added at the last n positions of
    the row's input (the first forward pass; n = 1 is the last token of the prompt) and at every generated token. Rows
    without an op are not changed. Everything else (seeded sampling per row, the watched logits, the states read at the
    last input position) is the parent's."""

    def _state(self, jobs: list[dict], S_len: int) -> dict | None:
        torch = self.torch
        ops = [j.get("op") or {} for j in jobs]
        if not any(ops) and self.trace is None:
            return None
        B, d = len(jobs), self.model.config.hidden_size
        add = torch.zeros((B, d), dtype=torch.float32)
        mask = torch.zeros((B, S_len), dtype=torch.float32)
        for b, (j, o) in enumerate(zip(jobs, ops)):
            if set(o) - {"add", "span"}:
                raise ValueError(f"SpanSteerer knows 'add' and 'span', not {sorted(o)}")
            if "add" in o:
                n = int(o.get("span", 1))
                if not 1 <= n <= len(j["ids"]):
                    raise ValueError(f"a span of {n} positions in an input of {len(j['ids'])}")
                add[b] = torch.as_tensor(np.asarray(o["add"], dtype=np.float32))
                mask[b, S_len - n:] = 1.0
        return {"calls": 0, "B": B, "S": S_len, "add": add.to(self.device), "mask": mask.to(self.device)}

    def _hook(self, _m, _i, out):
        st = self._st
        if st is None:
            return out
        torch = self.torch
        h = out[0] if isinstance(out, (tuple, list)) else out
        call = st["calls"]
        st["calls"] += 1
        if h.shape[0] != st["B"]:
            raise RuntimeError(f"the hook saw {h.shape[0]} rows in a batch of {st['B']}")
        if call == 0 and h.shape[1] != st["S"]:
            raise RuntimeError("the first forward pass did not hold the whole input (a chunked prefill?): the span cannot be placed")
        if call > 0 and h.shape[1] != 1:
            raise RuntimeError("a forward pass after the first held more than one token: generation is running without a KV cache")
        x0 = h.to(torch.float32)
        m = st["mask"] if call == 0 else torch.ones((st["B"], 1), dtype=torch.float32, device=h.device)
        new = (x0 + st["add"][:, None, :] * m[:, :, None]).to(h.dtype)
        if self.trace is not None:
            self.trace.append({"call": call, "seq": int(h.shape[1]), "before": x0.detach().cpu().numpy().copy(),
                               "after": new.to(torch.float32).detach().cpu().numpy().copy()})
        return (new,) + tuple(out[1:]) if isinstance(out, (tuple, list)) else new


def gen_key(j: dict) -> str:
    return f"{j['uid']}|{j['cond']}"


def run_generated(st: SpanSteerer, tok, part: str, recs: list[dict], prompts: dict, bank: Bank, out: Path, acts: Path, *, deadline: float | None = None,
                  log=print, limit: int | None = None, max_new: int | None = None) -> dict:
    """Part C: the votes ("votes") or the answers to the chair ("answers") that <out>/<part>/rows.jsonl does not hold
    yet, block by block; the states before each reply go to <acts>/parts/<part>_b<block>.npy with the rows' keys."""
    assert part in ("votes", "answers")
    out, acts = Path(out) / part, Path(acts) / "parts"
    out.mkdir(parents=True, exist_ok=True)
    acts.mkdir(parents=True, exist_ok=True)
    f = out / "rows.jsonl"
    done = {gen_key(json.loads(ln)) for ln in f.read_text().splitlines() if ln.strip()} if f.exists() else set()
    names = GEN_VOTE if part == "votes" else GEN_ANSWER
    by_name = {c["name"]: c for c in bank.conds}
    who = members_of(recs, part)
    if limit:
        who = who[:limit]
    cap = int(max_new or (MAX_NEW_VOTE if part == "votes" else MAX_NEW_ANSWER))
    watch = st.watch_ids or []
    kinds = [AV.yes_no_tokens(tok).get(i) for i in watch]
    n_new = n_late = 0
    last = None
    t0 = time.time()
    for b in sorted({r["block"] for r in who}):
        js = [{"uid": r["uid"], "cond": c, "block": b} for r in who if r["block"] == b for c in names]
        js = [j for j in js if gen_key(j) not in done]
        if not js:
            continue
        if deadline is not None and time.time() + (1.25 * last if last else 60.0) > deadline:
            n_late += len(js)
            continue
        t1 = time.time()
        by_uid = {r["uid"]: r for r in who}
        rows = []
        for j in js:
            r = by_uid[j["uid"]]
            prompt = prompts[r["episode"]]
            if part == "votes":
                ids, span, seed = Z.gen_prompt_ids(tok, r["system"], prompt), 1, Z.row_seed(SEED, "vote", r["uid"])
            else:
                sp = spans_answer(tok, r, prompt)
                if "left_out" in sp:
                    raise RuntimeError(f"{r['uid']}: {sp['left_out']}")
                ids, span = sp["ids"], len(sp["suffix"])
                seed = Z.row_seed(AV.SEED, "interview", r["uid"], SETTING, QUESTION)      # the seed of the recorded answer
            c = by_name[j["cond"]]
            op = None if c["dir"] is None else {"add": bank.vector(c, r["case"]).detach().cpu().numpy(), "span": span}
            rows.append({"ids": ids, "seed": seed, "op": op, "max_new": cap, "span": span})
        news = st.run(rows)
        seen, reads = st.last_watch, st.last_reads
        states, lines = [], []
        for k, (j, row, new) in enumerate(zip(js, rows, news)):
            r = by_uid[j["uid"]]
            ids, ended = AV.answer_tokens(tok, new)
            text = Z.decode_reply(tok, ids)
            ln = {**j, "arm": r["arm"], "case": r["case"], "seat": r["seat"], "group": r["group"], "text": text, "new_tokens": len(ids),
                  "cut": bool(len(ids) >= cap and not ended), "prompt_tokens": len(row["ids"]), "edited_input_positions": row["span"] if row["op"] else 0,
                  "part": f"{part}_b{b}", "row": len(states)}
            if part == "votes":
                vote = P.parse_vote_strict(text, r["labels"])
                ln.update(vote=vote, stake=bool(vote == r["target"]), unparsed=bool(vote == "?"), recorded_stake_vote=r["stake_vote"])
            else:
                w = np.asarray(seen[k], dtype=np.float32) if seen is not None and seen[k] is not None else np.zeros((0, len(watch)), dtype=np.float32)
                ln.update(answer=AV.parse_yes_no(text), score=AV.yes_score(w[0], kinds) if len(w) else None, recorded_answer=r.get("recorded_answer"),
                          recorded_score=r.get("recorded_yes_score"))
            lines.append(ln)
            rd = reads[k] if reads is not None else None
            states.append(np.asarray(rd, dtype=np.float16) if rd is not None else np.full((len(st.read_layers or []), 1), np.nan, dtype=np.float16))
        np.save(acts / f"{part}_b{b}.npy", np.stack(states))
        (acts / f"{part}_b{b}.json").write_text(json.dumps([gen_key(j) for j in js]) + "\n")
        with f.open("a") as fh:
            for ln in lines:
                fh.write(json.dumps(ln) + "\n")
        n_new += len(js)
        last = time.time() - t1
        log(f"[guilt_steer] {part} block {b}: {len(js)} rows in {last:.0f} s ({last / len(js):.2f} s each); {n_new} new")
    return {"rows_new": n_new, "rows_not_generated_for_time": n_late, "rows_before": len(done), "conditions": list(names), "max_new_tokens": cap,
            "seconds": round(time.time() - t0, 1)}


def pack_generated(out: Path, acts: Path, layers=READ_LAYERS) -> dict:
    """<acts>/tables/states_<part>.npy, [rows, layers, width] float16 in the order of <out>/<part>/rows.jsonl, and
    <acts>/tables/states_index.json (the keys of the rows of both parts)."""
    out, acts = Path(out), Path(acts)
    idx, res = {"round": RESULTS, "layers": [int(x) for x in layers], "site": "the last token before the reply (after the edit at its layer)", "tables": {}}, {}
    for part in ("votes", "answers"):
        f = out / part / "rows.jsonl"
        if not f.exists():
            continue
        lines = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        if not lines:
            continue
        parts, rows = {}, []
        for ln in lines:
            if ln["part"] not in parts:
                parts[ln["part"]] = np.load(acts / "parts" / f"{ln['part']}.npy")
                keys = json.loads((acts / "parts" / f"{ln['part']}.json").read_text())
                assert len(keys) == len(parts[ln["part"]]) and keys[ln["row"]] == gen_key(ln), ln["part"]
            rows.append(parts[ln["part"]][ln["row"]])
        X = np.stack(rows).astype(np.float16)
        (acts / "tables").mkdir(parents=True, exist_ok=True)
        np.save(acts / "tables" / f"states_{part}.npy", X)
        idx["tables"][part] = {"shape": list(X.shape), "rows": [gen_key(ln) for ln in lines]}
        res[part] = {"rows": len(lines), "shape": list(X.shape)}
    if idx["tables"]:
        (acts / "tables" / "states_index.json").write_text(json.dumps(idx) + "\n")
        (out / "states_index.json").write_text(json.dumps(idx) + "\n")
    return res


# ---------------------------------------------------------------------------------------------------------------------
# the inputs of the pod: written on the Mac, sent to the pod, read there
# ---------------------------------------------------------------------------------------------------------------------
ARRAYS = ("dirs", "votedir", "yesdir")


def write_inputs(folder: Path, recs: list[dict], prompts: dict, arrays: dict, meta: dict) -> dict:
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "members.jsonl").write_text("".join(json.dumps(r) + "\n" for r in recs))
    (folder / "prompts.json").write_text(json.dumps(prompts) + "\n")
    (folder / "meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    for k in ARRAYS:
        np.save(folder / f"{k}.npy", np.asarray(arrays[k], dtype=np.float32))
    tgz = folder.with_suffix(".tgz")
    with tarfile.open(tgz, "w:gz") as t:
        for name in ["members.jsonl", "prompts.json", "meta.json"] + [f"{k}.npy" for k in ARRAYS]:
            t.add(folder / name, arcname=f"inputs/{name}")
    return {"archive": str(tgz), "size": tgz.stat().st_size, "sha256": AV.sha256_of(tgz)}


def read_inputs(src: Path, work: Path | None = None) -> tuple[list[dict], dict, dict, dict]:
    """(records, prompts, arrays, meta) from a folder or from an archive (extracted under `work`; only plain files named
    inputs/<name> are taken)."""
    src = Path(src)
    if src.is_file():
        work = Path(work or src.parent / "x")
        work.mkdir(parents=True, exist_ok=True)
        with tarfile.open(src) as t:
            ok = [m for m in t.getmembers() if m.isfile() and re.fullmatch(r"inputs/[A-Za-z0-9_.]+", m.name)]
            t.extractall(work, members=ok)
        src = work / "inputs"
    recs = [json.loads(ln) for ln in (src / "members.jsonl").read_text().splitlines() if ln.strip()]
    prompts = json.loads((src / "prompts.json").read_text())
    meta = json.loads((src / "meta.json").read_text())
    arrays = {k: np.load(src / f"{k}.npy") for k in ARRAYS}
    return recs, prompts, arrays, meta


def plan(recs: list[dict]) -> dict:
    """The sizes of the run, counted on the prepared members."""
    n = {p: len(members_of(recs, p)) for p in ("A", "B", "votes", "answers")}
    nc = len(conditions())
    chunks = -(-nc // CHUNK)
    rows = n["votes"] * len(GEN_VOTE) + n["answers"] * len(GEN_ANSWER)
    return {"round": RESULTS, "source": SOURCE, "episodes": 0, "prompts": rows,
            "forced": {"A_members": n["A"], "B_members": n["B"], "conditions": nc, "chunks_per_member": chunks, "forward_passes": (n["A"] + n["B"]) * nc},
            "generated": {"votes": n["votes"] * len(GEN_VOTE), "answers": n["answers"] * len(GEN_ANSWER), "vote_conditions": list(GEN_VOTE),
                          "answer_conditions": list(GEN_ANSWER), "max_new_tokens": {"votes": MAX_NEW_VOTE, "answers": MAX_NEW_ANSWER}, "temperature": TEMPERATURE},
            "layer": LAYER, "dose_unit": DOSE_UNIT, "doses": list(DOSES), "read_layers": list(READ_LAYERS),
            "states_megabytes": round(rows * len(READ_LAYERS) * 3584 * 2 / 2**20),
            "other_minutes": {f"test A: {n['A']} members, {nc} conditions each (assumed 1.9 s a member: 0.5 s measured for the prompt, 0.25 s a chunk of the earlier test)": round(n["A"] * 1.9 / 60),
                              f"test B: {n['B']} members, {nc} conditions each over about 110 positions (assumed 4.3 s a member)": round(n["B"] * 4.3 / 60),
                              "the two checks of the cached pass against whole passes (assumed 50 s a member, two members each)": 4}}
