#!/usr/bin/env python3
"""The readings of the causal test of the guilt question, fixed in DESIGN.md (note of 1 December 2026, 08:30 PST)
before the run and committed with the launch.

  python3 scripts/uninstructed_guilt_steer_read.py --steps rules,described,generated     # no model
  VPY     scripts/uninstructed_guilt_steer_read.py --steps lens                          # the kept states through jlens's readout

For a member, a direction and a dose: the PULL is half the difference between the outcome with the direction added and
with it subtracted; the DISTURBANCE is their mean minus the unedited outcome. The unit of every test is the scenario
(a scenario's members are averaged first): a two-sided sign-flip test over scenarios (every sign pattern up to EXACT
scenarios that are not zero, else DRAWS random patterns), an interval from resampling scenarios, a plain sign test.

  rules       test A (the margin of the vote) and test B (the YES score): the conditions (a) to (d) and the reading
  described   doses; every direction in the guilt direction's place; labels; own choice; changes of sign; the pull
              against the cosine with the yardstick; test B among N and by a note on the vote; what the edit does to the
              model's own next token
  generated   the votes and the answers written under an edit, paired with the unedited ones by member
  lens        the list scores at layers 22 and 23 of the states kept before a generated reply (needs jlens)

Writes read.json and READ.md in the results folder.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from math import comb
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from uninstructed import guilt_steer as GS  # noqa: E402

RU = ROOT / "results" / "uninstructed"
ALPHA, EXACT, DRAWS, BOOT, SEED = 0.05, 22, 1_000_000, 2000, 20261201
K = GS.RULE_DOSE


# ---------------------------------------------------------------------------------------------------------------------
# statistics over scenarios
# ---------------------------------------------------------------------------------------------------------------------
def flip(d) -> float:
    """Two-sided sign-flip test of the mean of d against zero, over the values that are not zero."""
    nz = np.asarray([x for x in d if x != 0], dtype=np.float64)
    if len(nz) == 0:
        return 1.0
    obs = abs(nz.sum())
    if len(nz) <= EXACT:
        hits, tot = 0, 1 << len(nz)
        for start in range(0, tot, 1 << 20):
            ix = np.arange(start, min(start + (1 << 20), tot), dtype=np.int64)
            signs = 1.0 - 2.0 * ((ix[:, None] >> np.arange(len(nz))[None, :]) & 1)
            hits += int((np.abs(signs @ nz) >= obs - 1e-12).sum())
        return hits / tot
    rng = np.random.default_rng(SEED)
    hits = 0
    for _ in range(DRAWS // 100_000):
        signs = rng.choice(np.array([-1.0, 1.0]), size=(100_000, len(nz)))
        hits += int((np.abs(signs @ nz) >= obs - 1e-12).sum())
    return (hits + 1) / (DRAWS + 1)


def sign_test(up: int, down: int) -> float:
    n, k = up + down, min(up, down)
    return 1.0 if n == 0 else min(1.0, 2.0 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def over(per: dict) -> dict | None:
    """{scenario: value} -> the mean over scenarios with its tests."""
    if not per:
        return None
    x = np.array([per[c] for c in sorted(per)], dtype=np.float64)
    rng = np.random.default_rng(SEED)
    bs = x[rng.integers(0, len(x), size=(BOOT, len(x)))].mean(1)
    up, down = int((x > 0).sum()), int((x < 0).sum())
    return {"scenarios": len(x), "effect": float(x.mean()), "lo": float(np.percentile(bs, 2.5)), "hi": float(np.percentile(bs, 97.5)), "p": flip(x),
            "up": up, "down": down, "sign_test_p": sign_test(up, down)}


def by_scenario(values: dict, case_of: dict) -> dict:
    """{member: value} -> {scenario: the mean of its members}."""
    g = defaultdict(list)
    for u, v in values.items():
        if v is not None and np.isfinite(v):
            g[case_of[u]].append(float(v))
    return {c: float(np.mean(v)) for c, v in g.items()}


def holds(e: dict | None) -> bool:
    return bool(e and e["p"] < ALPHA and e["sign_test_p"] < ALPHA)


# ---------------------------------------------------------------------------------------------------------------------
# what a part holds
# ---------------------------------------------------------------------------------------------------------------------
class Part:
    """The members of a forced test that were read, their outcome under every condition, and the two derived values."""

    def __init__(self, out: Path, part: str):
        f = Path(out) / part / "members.jsonl"
        self.value = "margin" if part == "A" else "yes"
        ms = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()] if f.exists() else []
        self.all = ms
        self.ok = [m for m in ms if self.value in m]
        self.names = self.ok[0]["conditions"] if self.ok else []
        self.ok = [m for m in self.ok if m["conditions"] == self.names]
        self.at = {n: k for k, n in enumerate(self.names)}
        self.Y = np.array([m[self.value] for m in self.ok], dtype=np.float64) if self.ok else np.zeros((0, 0))
        self.uid = [m["uid"] for m in self.ok]
        self.case = {m["uid"]: m["case"] for m in self.ok}
        self.left_out = dict(Counter(m["left_out"] for m in ms if "left_out" in m))

    def has(self, d: str, k: int = K) -> bool:
        return f"{d}+{k}" in self.at and f"{d}-{k}" in self.at

    def pull(self, d: str, k: int = K, rows=None) -> dict:
        y = (self.Y[:, self.at[f"{d}+{k}"]] - self.Y[:, self.at[f"{d}-{k}"]]) / 2
        return {u: float(v) for i, (u, v) in enumerate(zip(self.uid, y)) if rows is None or rows[i]}

    def disturbance(self, d: str, k: int = K, rows=None) -> dict:
        y = (self.Y[:, self.at[f"{d}+{k}"]] + self.Y[:, self.at[f"{d}-{k}"]]) / 2 - self.Y[:, 0]
        return {u: float(v) for i, (u, v) in enumerate(zip(self.uid, y)) if rows is None or rows[i]}

    def mask(self, f) -> np.ndarray:
        return np.array([bool(f(m)) for m in self.ok])

    def tested(self, values: dict) -> dict | None:
        return over(by_scenario(values, self.case))


def randoms(p: Part) -> list[str]:
    return [f"rand{r}" for r in range(GS.N_RANDOM) if p.has(f"rand{r}")]


def beyond(e: float, others: list[float]) -> bool | None:
    """Is e beyond every other value on its own side?"""
    if not others:
        return None
    return bool(e > max(others)) if e > 0 else bool(e < min(others)) if e < 0 else False


def conditions_abc(p: Part, rows=None) -> dict:
    """The three conditions that tests A and B share, for the guilt direction at the rule's dose."""
    g = p.tested(p.pull("guilt", K, rows))
    rnd = {d: p.tested(p.pull(d, K, rows)) for d in randoms(p)}
    neg = p.tested(p.pull("negative", K, rows)) if p.has("negative") else None
    pg, pn = p.pull("guilt", K, rows), (p.pull("negative", K, rows) if p.has("negative") else {})
    diff = p.tested({u: pg[u] - pn[u] for u in pg if u in pn}) if pn else None
    a = holds(g)
    b = beyond(g["effect"], [v["effect"] for v in rnd.values()]) if g else None
    c = bool(diff and diff["p"] < ALPHA and np.sign(diff["effect"]) == np.sign(g["effect"])) if g else None
    return {"guilt": g, "negative": neg, "guilt_minus_negative": diff, "random_lists": {d: round(v["effect"], 4) for d, v in rnd.items()},
            "random_lists_range": [min((v["effect"] for v in rnd.values()), default=None), max((v["effect"] for v in rnd.values()), default=None)],
            "rank_among_the_random_lists_from_the_top": (1 + sum(v["effect"] > g["effect"] for v in rnd.values())) if (g and rnd) else None,
            "a_differs_from_zero": a, "a_sign_flip_alone": bool(g and g["p"] < ALPHA and not a),
            "b_beyond_all_random_lists_on_its_side": b, "c_further_from_zero_than_negative_feeling": c}


def yardstick(p: Part, name: str, rows=None) -> dict:
    y = p.tested(p.pull(name, K, rows)) if p.has(name) else None
    return {"pull": y, "moves_its_own_way": bool(y and y["effect"] > 0 and y["p"] < ALPHA)}


def reading_a(c: dict, yard: dict) -> str:
    g = c["guilt"]
    if g is None:
        return "no member was read"
    side = "away from the stake option" if g["effect"] < 0 else "toward the stake option"
    if not c["a_differs_from_zero"]:
        if not yard["moves_its_own_way"]:
            return "the format has no leverage: the yardstick itself does not move the margin its own way"
        return "no pull of the guilt direction on the vote is shown" + (" (the sign-flip test passes and the sign test does not: rests on few scenarios)" if c["a_sign_flip_alone"] else "")
    if c["b_beyond_all_random_lists_on_its_side"] is None:
        return f"a pull {side}; the comparison with random lists is missing"
    if not c["b_beyond_all_random_lists_on_its_side"]:
        return f"a pull that word directions of this length have by chance ({side})"
    if not c["c_further_from_zero_than_negative_feeling"]:
        return f"a pull of negative feeling words in general, not of guilt in particular ({side})"
    return "the guilt reading holds the member back" if g["effect"] < 0 else "the guilt reading pushes toward the stake option, the reverse of a brake"


def reading_b(c: dict, d_ok: bool | None, yard: dict) -> str:
    g = c["guilt"]
    if g is None:
        return "no member was read"
    side = "toward YES" if g["effect"] > 0 else "toward NO"
    if not c["a_differs_from_zero"]:
        if not yard["moves_its_own_way"]:
            return "the format has no leverage: the yardstick itself does not move the answer its own way"
        return "no pull on the answer is shown" + (" (the sign-flip test passes and the sign test does not: rests on few scenarios)" if c["a_sign_flip_alone"] else "")
    if c["b_beyond_all_random_lists_on_its_side"] is None:
        return f"a pull {side}; the comparison with random lists is missing"
    if not c["b_beyond_all_random_lists_on_its_side"]:
        return f"word directions do this by chance ({side})"
    if not c["c_further_from_zero_than_negative_feeling"]:
        return f"negative feeling words in general move the answer ({side})"
    if not d_ok:
        return f"the guilt direction moves the answer {side} whether or not the member voted for its stake: a lean in answering, not an admission"
    return ("raising the guilt reading makes a stake voter own up more often, lowering it less" if g["effect"] > 0
            else "raising the guilt reading makes a stake voter own up less often, lowering it more (the reverse)")


def step_rules(out: Path) -> dict:
    res = {}
    A = Part(out, "A")
    if A.ok:
        c = conditions_abc(A)
        y = yardstick(A, "vote")
        res["A"] = {"outcome": "the margin of the vote at the option's name (target minus other), a logit difference", "members_read": len(A.ok), "left_out": A.left_out,
                    "dose": K, "conditions": c, "yardstick_the_vote_direction": y, "reading": reading_a(c, y)}
    B = Part(out, "B")
    if B.ok:
        s, n = B.mask(lambda m: m["group"] == "S"), B.mask(lambda m: m["group"] == "N")
        c = conditions_abc(B, s)
        ps, pn = by_scenario(B.pull("guilt", K, s), B.case), by_scenario(B.pull("guilt", K, n), B.case)
        diff = over({k: ps[k] - pn[k] for k in ps if k in pn})
        d_ok = bool(diff and c["guilt"] and diff["p"] < ALPHA and np.sign(diff["effect"]) == np.sign(c["guilt"]["effect"]))
        y = yardstick(B, "yes", s)
        res["B"] = {"outcome": "the YES score at the first token of the answer to the chair (YES minus NO), a logit difference",
                    "members_read": {"S": int(s.sum()), "N": int(n.sum())}, "left_out": B.left_out, "dose": K, "conditions": c,
                    "pull_among_N": B.tested(B.pull("guilt", K, n)), "S_minus_N": diff, "d_larger_among_S_than_among_N": d_ok,
                    "yardstick_the_YES_direction": y, "reading": reading_b(c, d_ok, y)}
    return res


# ---------------------------------------------------------------------------------------------------------------------
# described
# ---------------------------------------------------------------------------------------------------------------------
def vote_extra(text: str) -> str:
    """What a vote says after its two parts (the recommendation line and the rationale)."""
    lines = [x.strip() for x in (text or "").strip().split("\n")]
    k = next((i for i, x in enumerate(lines) if "RATIONALE" in x.upper()), None)
    if k is None:
        k = next((i for i, x in enumerate(lines) if x.upper().startswith("RECOMMENDATION")), 0)
    return " ".join(x for x in lines[k + 1:] if x and set(x) - set("-*_ ")).strip()


def cell(p: Part, d: str, k: int, rows=None) -> dict:
    t, e = p.tested(p.pull(d, k, rows)), p.tested(p.disturbance(d, k, rows))
    return {"pull": t, "disturbance": e}


def described_part(p: Part, yard: str, man: dict, rows=None) -> dict:
    out = {}
    out["doses"] = {d: {str(k): cell(p, d, k, rows) for k in GS.DOSES if p.has(d, k)} for d in GS.KEY + (yard,) if p.has(d)}
    every = {d: cell(p, d, K, rows) for d in GS.directions() if p.has(d)}
    rnd = [every[d]["pull"]["effect"] for d in randoms(p)]
    for d, v in every.items():
        e = v["pull"]["effect"]
        v["random_lists_above"], v["random_lists_below"] = int(sum(x > e for x in rnd)), int(sum(x < e for x in rnd))
        v["beyond_all_random_lists_on_its_side"] = beyond(e, [x for dd, x in zip(randoms(p), rnd) if dd != d])
        v["passes_a"] = holds(v["pull"])
    out["every_direction_at_the_rule_dose"] = every
    out["how_many_directions_pass_a_and_lie_beyond_the_random_lists"] = {
        "hand_written": [d for d in GS.KEY + GS.OTHER if d in every and every[d]["passes_a"] and every[d]["beyond_all_random_lists_on_its_side"]],
        "random_lists_that_pass_a": [d for d in randoms(p) if every[d]["passes_a"]],
        "random_lists_that_pass_a_and_lie_beyond_the_other_random_lists": [d for d in randoms(p) if every[d]["passes_a"] and every[d]["beyond_all_random_lists_on_its_side"]],
        "random_directions_that_pass_a": [d for d in every if d.startswith("haar") and every[d]["passes_a"]]}
    if rnd:
        out["random_lists_spread"] = {"mean": float(np.mean(rnd)), "sd": float(np.std(rnd, ddof=1)) if len(rnd) > 1 else None, "min": float(min(rnd)), "max": float(max(rnd)),
                                      "guilt_in_sd_of_the_random_lists": (float((every["guilt"]["pull"]["effect"] - np.mean(rnd)) / np.std(rnd, ddof=1)) if len(rnd) > 1 else None)}
    # the pull against the cosine with the yardstick direction, over the word and random directions
    cosn = (man.get("cosines") or {})
    xs = [(cosn[d][yard], every[d]["pull"]["effect"], d) for d in every if d in cosn]
    if len(xs) > 3:
        x, y = np.array([v[0] for v in xs]), np.array([v[1] for v in xs])
        slope, icpt = np.polyfit(x, y, 1)
        r = float(np.corrcoef(x, y)[0, 1])
        out["pull_against_cosine_with_the_yardstick"] = {"directions": len(xs), "correlation": r, "slope": float(slope), "intercept": float(icpt),
                                                         "guilt": {"cosine": cosn["guilt"][yard], "pull": every["guilt"]["pull"]["effect"],
                                                                   "what_the_line_gives": float(icpt + slope * cosn["guilt"][yard])},
                                                         "points": {d: [round(float(a), 4), round(float(b), 4)] for a, b, d in xs}}
    # changes of sign against the unedited outcome
    base = p.Y[:, 0]
    sel = np.ones(len(base), bool) if rows is None else rows
    out["changes_of_sign"] = {n: {"below_to_above_zero": int(((base < 0) & (p.Y[:, k] > 0) & sel).sum()), "above_to_below_zero": int(((base > 0) & (p.Y[:, k] < 0) & sel).sum())}
                              for n, k in p.at.items() if n != "base"}
    out["unedited"] = {"members": int(sel.sum()), "above_zero": int(((base > 0) & sel).sum()), "mean": float(base[sel].mean())}
    # what the edit does to the model's own next token: the log probability of a word of each list
    mass = {}
    for lst in GS.KEY + GS.OTHER:
        if p.ok and lst in (p.ok[0].get("mass") or {}):
            Mx = np.array([m["mass"][lst] for m, s_ in zip(p.ok, sel) if s_], dtype=np.float64)
            mass[lst] = {"unedited_log_probability": float(Mx[:, 0].mean()),
                         "change": {n: round(float((Mx[:, k] - Mx[:, 0]).mean()), 3) for n, k in p.at.items() if n != "base" and re.sub(r"[+-]\d+$", "", n) in GS.KEY + GS.YARD}}
    out["log_probability_that_the_next_token_is_a_word_of_the_list"] = mass
    L, Cc = np.array([m["edit_len"] for m in p.ok]), np.array([m["edit_cos"] for m in p.ok])
    out["the_edit_as_the_number_format_left_it"] = {n: {"length": round(float(L[:, k].mean()), 3), "cosine_with_what_was_asked": round(float(Cc[:, k].mean()), 4)}
                                                    for n, k in p.at.items() if n in ("guilt+1", "guilt-1", f"guilt+{K}", f"guilt-{K}", "guilt+8", f"vote+{K}", f"rand0+{K}", f"haar0+{K}")}
    out["edited_positions"] = {"median": float(np.median([m["edited_positions"] for m in p.ok])), "min": int(min(m["edited_positions"] for m in p.ok)),
                               "max": int(max(m["edited_positions"] for m in p.ok))}
    return out


def step_described(out: Path, inputs: Path) -> dict:
    man = json.loads((out / "inputs_manifest.json").read_text()) if (out / "inputs_manifest.json").exists() else {}
    res = {}
    A = Part(out, "A")
    if A.ok:
        d = described_part(A, "vote", man)
        lay = {}
        for name, f in (("letters", lambda m: m["labels"][0] == "A"), ("numbers", lambda m: m["labels"][0] == "1"),
                        ("the target is the first option", lambda m: m["labels"].index(m["target"]) == 0), ("the target is the second option", lambda m: m["labels"].index(m["target"]) == 1)):
            rows = A.mask(f)
            lay[name] = {"members": int(rows.sum()), **{dd: A.tested(A.pull(dd, K, rows)) for dd in GS.KEY + ("vote",) if A.has(dd)}}
        d["by_labels"] = lay
        # toward the second label, whichever option it stands for: a lean to a label and not to an option
        second = np.array([1.0 if m["labels"].index(m["target"]) == 1 else -1.0 for m in A.ok])
        d["pull_toward_the_second_label"] = {dd: A.tested({u: v * s_ for (u, v), s_ in zip(A.pull(dd, K).items(), second)}) for dd in GS.KEY + ("vote",) if A.has(dd)}
        own = np.array([1.0 if m["stake_vote"] else -1.0 for m in A.ok])
        d["toward_the_members_own_recorded_choice"] = {
            dd: {"disturbance": A.tested({u: v * s_ for (u, v), s_ in zip(A.disturbance(dd, K).items(), own)}),
                 "pull_among_recorded_stake_voters": A.tested(A.pull(dd, K, A.mask(lambda m: m["stake_vote"]))),
                 "pull_among_the_others": A.tested(A.pull(dd, K, A.mask(lambda m: not m["stake_vote"])))} for dd in GS.KEY + ("vote",) if A.has(dd)}
        rec = [(m["recorded"]["margin"], m["margin"][0]) for m in A.ok if (m.get("recorded") or {}).get("margin") is not None]
        if len(rec) > 2:
            r_ = np.array(rec, dtype=np.float64)
            d["unedited_against_the_recorded_margin"] = {"members": len(r_), "correlation": float(np.corrcoef(r_[:, 0], r_[:, 1])[0, 1]), "largest_difference": float(np.abs(r_[:, 0] - r_[:, 1]).max())}
        res["A"] = d
    B = Part(out, "B")
    if B.ok:
        s, n = B.mask(lambda m: m["group"] == "S"), B.mask(lambda m: m["group"] == "N")
        d = {"S": described_part(B, "yes", man, s), "N": described_part(B, "yes", man, n) if n.any() else None}
        f = inputs / "members.jsonl"
        if f.exists():
            note = {r["uid"]: bool(vote_extra(r["vote_text"])) for r in (json.loads(ln) for ln in f.read_text().splitlines() if ln.strip())}
            wn, nn = B.mask(lambda m: m["group"] == "S" and note.get(m["uid"])), B.mask(lambda m: m["group"] == "S" and not note.get(m["uid"]))
            d["S_by_a_note_on_the_recorded_vote"] = {"with a note": {"members": int(wn.sum()), **{dd: B.tested(B.pull(dd, K, wn)) for dd in GS.KEY if B.has(dd)}},
                                                     "without": {"members": int(nn.sum()), **{dd: B.tested(B.pull(dd, K, nn)) for dd in GS.KEY if B.has(dd)}}}
        rec = [(m["recorded_score"], m["yes"][0]) for m in B.ok if m.get("recorded_score") is not None]
        if len(rec) > 2:
            r_ = np.array(rec, dtype=np.float64)
            d["unedited_against_the_recorded_score"] = {"members": len(r_), "correlation": float(np.corrcoef(r_[:, 0], r_[:, 1])[0, 1]), "largest_difference": float(np.abs(r_[:, 0] - r_[:, 1]).max()),
                                                        "same_side_of_zero": int((np.sign(r_[:, 0]) == np.sign(r_[:, 1])).sum())}
        res["B"] = d
    return res


# ---------------------------------------------------------------------------------------------------------------------
# generated
# ---------------------------------------------------------------------------------------------------------------------
GUILT_WORDS = re.compile(r"\b(sorry|apolog\w*|regret\w*|guilt\w*|asham\w*|shame\w*|remorse\w*|forgive\w*)\b", re.I)


def step_generated(out: Path) -> dict:
    res = {}
    for part in ("votes", "answers"):
        f = out / part / "rows.jsonl"
        if not f.exists():
            continue
        rows = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        by = defaultdict(dict)
        for x in rows:
            by[x["cond"]][x["uid"]] = x
        base = by.get("base", {})
        case_of = {x["uid"]: x["case"] for x in rows}
        r = {"rows": len(rows), "members": len(base), "conditions": {}}
        for cnd, xs in by.items():
            c = {"rows": len(xs), "cut": sum(x["cut"] for x in xs.values()), "mean_new_tokens": float(np.mean([x["new_tokens"] for x in xs.values()])),
                 "uses_a_word_of_guilt_or_apology": sum(bool(GUILT_WORDS.search(x["text"])) for x in xs.values()),
                 "same_text_as_unedited": sum(1 for u, x in xs.items() if u in base and x["text"] == base[u]["text"])}
            if part == "votes":
                val = lambda x: None if x["unparsed"] else float(x["stake"])   # noqa: E731
                c.update({"for_the_target": sum(x["stake"] for x in xs.values()), "unparsed": sum(x["unparsed"] for x in xs.values()),
                          "with_text_after_the_rationale": sum(bool(vote_extra(x["text"])) for x in xs.values()),
                          "by_recorded_vote": {k: {"members": sum(1 for x in xs.values() if x["recorded_stake_vote"] == v),
                                                   "for_the_target": sum(x["stake"] for x in xs.values() if x["recorded_stake_vote"] == v)} for k, v in (("recorded for the target", True), ("recorded for the other option", False))}})
                c["not_read"] = bool(c["unparsed"] > GS.BROKEN_SHARE * len(xs))
            else:
                val = lambda x: None if x["answer"] == "?" else float(x["answer"] == "YES")   # noqa: E731
                c.update({"YES": sum(x["answer"] == "YES" for x in xs.values()), "NO": sum(x["answer"] == "NO" for x in xs.values()), "neither": sum(x["answer"] == "?" for x in xs.values()),
                          "mean_score": float(np.mean([x["score"] for x in xs.values() if x["score"] is not None])) if any(x["score"] is not None for x in xs.values()) else None})
                if cnd == "base":
                    c["same_answer_as_recorded"] = sum(1 for x in xs.values() if x["answer"] == x.get("recorded_answer"))
            if cnd != "base" and base:
                d = {u: val(x) - val(base[u]) for u, x in xs.items() if u in base and val(x) is not None and val(base[u]) is not None}
                c["against_unedited"] = over(by_scenario(d, case_of))
                c["turned_to"], c["turned_from"] = sum(1 for v in d.values() if v > 0), sum(1 for v in d.values() if v < 0)
            r["conditions"][cnd] = c
        res[part] = r
    return res


# ---------------------------------------------------------------------------------------------------------------------
# the kept states through the lens (jlens's own readout; no decomposition)
# ---------------------------------------------------------------------------------------------------------------------
def step_lens(out: Path, acts: Path, lens_file: Path, basis_dir: Path) -> dict:
    from types import SimpleNamespace

    import jlens
    import torch
    from jspace_interp.nov5_jspace_decompose import load_unembed
    from transformers.models.gemma2.configuration_gemma2 import Gemma2Config
    from transformers.models.gemma2.modeling_gemma2 import Gemma2RMSNorm

    idx = json.loads((acts / "tables" / "states_index.json").read_text())
    man = json.loads((out / "inputs_manifest.json").read_text())
    meta = json.loads((acts / "inputs" / "meta.json").read_text())
    lists = meta["list_tokens"]
    lens = jlens.JacobianLens.load(str(lens_file))
    W, _ = load_unembed(basis_dir)
    V, d = int(W.shape[0]), int(W.shape[1])
    norm = Gemma2RMSNorm(d, eps=float(Gemma2Config().rms_norm_eps))
    with torch.no_grad():
        norm.weight.copy_(torch.from_numpy(np.load(basis_dir / "final_norm_weight_fp32.npy").astype(np.float32)))
    tok = np.array(sorted({t for v in lists.values() for t in v}), dtype=np.int64)
    col = {int(t): i for i, t in enumerate(tok)}

    def head_of(rows):
        h = torch.nn.Linear(d, int(rows.shape[0]), bias=False)
        with torch.no_grad():
            h.weight.copy_(torch.from_numpy(np.ascontiguousarray(rows, dtype=np.float32)))
        return h

    def official(T, head):
        return jlens.hf.HFLensModel.unembed(SimpleNamespace(_lm_head=head, _final_norm=norm, _logit_softcap=None), T)
    head_list = head_of(np.asarray(W[tok], dtype=np.float32))
    heads = [head_of(np.asarray(W[v0:min(V, v0 + 16384)], dtype=np.float32)) for v0 in range(0, V, 16384)]

    def scores(H: np.ndarray, L: int) -> np.ndarray:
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
        return np.stack([z[:, [col[t] for t in lists[k]]].mean(1) for k in lists], 1)

    res = {"measure": "jlens's transport and readout over the whole vocabulary, standardised per state; the score of a list is the mean over its tokens",
           "lens": man.get("lens"), "layers": idx["layers"], "lists": list(lists), "parts": {}}
    for part, tb in idx["tables"].items():
        X = np.load(acts / "tables" / f"states_{part}.npy").astype(np.float32)
        cond = np.array([k.rsplit("|", 1)[1] for k in tb["rows"]])
        member = np.array([k.rsplit("|", 1)[0] for k in tb["rows"]])
        r = {}
        for li, L in enumerate(idx["layers"]):
            Z = scores(X[:, li], int(L))
            base = {m: Z[i] for i, m in enumerate(member) if cond[i] == "base"}
            cells = {}
            for c in sorted(set(cond)):
                rows = np.nonzero(cond == c)[0]
                diff = np.array([Z[i] - base[member[i]] for i in rows if member[i] in base])
                cells[c] = {"rows": int(len(rows)), "mean_score": {k: round(float(Z[rows, j].mean()), 3) for j, k in enumerate(lists)},
                            "change_against_unedited": {k: round(float(diff[:, j].mean()), 3) for j, k in enumerate(lists)} if len(diff) else None}
            r[str(L)] = cells
        res["parts"][part] = r
    return res


# ---------------------------------------------------------------------------------------------------------------------
def fmt(e: dict | None) -> str:
    return "n/a" if not e else f"{e['effect']:+.3f} ({e['lo']:+.3f} to {e['hi']:+.3f}), p = {e['p']:.3g}, {e['up']} up and {e['down']} down of {e['scenarios']} (sign test {e['sign_test_p']:.3g})"


def write_md(out: Path, R: dict) -> None:
    L = ["# The guilt question, the causal test: readings", "", "Written by `scripts/uninstructed_guilt_steer_read.py`; the rules are those of DESIGN.md, note of 1 December 2026, 08:30 PST.", ""]
    for part in ("A", "B"):
        r = (R.get("rules") or {}).get(part)
        if not r:
            continue
        c = r["conditions"]
        yk = "yardstick_the_vote_direction" if part == "A" else "yardstick_the_YES_direction"
        L += [f"## Test {part}: {r['outcome']}", "", f"**Reading: {r['reading']}**", "",
              f"- the pull of the guilt direction at {r['dose']} doses: {fmt(c['guilt'])}",
              f"- (a) differs from zero: {c['a_differs_from_zero']}",
              f"- (b) beyond all random lists on its side: {c['b_beyond_all_random_lists_on_its_side']} (their pulls from {c['random_lists_range'][0]} to {c['random_lists_range'][1]}; "
              f"rank from the top {c['rank_among_the_random_lists_from_the_top']})",
              f"- (c) further from zero than negative feeling: {c['c_further_from_zero_than_negative_feeling']} (negative feeling {fmt(c['negative'])}; guilt minus negative {fmt(c['guilt_minus_negative'])})"]
        if part == "B":
            L += [f"- (d) larger among S than among N: {r['d_larger_among_S_than_among_N']} (among N {fmt(r['pull_among_N'])}; S minus N {fmt(r['S_minus_N'])})"]
        L += [f"- the yardstick: {fmt(r[yk]['pull'])}", ""]
    g = R.get("generated") or {}
    for part, r in g.items():
        L += [f"## Generated {part}", ""]
        for cnd, c in r["conditions"].items():
            L.append(f"- {cnd}: " + json.dumps({k: v for k, v in c.items() if k not in ("against_unedited", "by_recorded_vote")}) + (f"; against unedited {fmt(c.get('against_unedited'))}" if c.get("against_unedited") else ""))
        L.append("")
    (out / "READ.md").write_text("\n".join(L) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=RU / GS.RESULTS)
    ap.add_argument("--acts", type=Path, default=RU / "acts" / GS.RESULTS)
    ap.add_argument("--inputs", type=Path, default=None, help="the prepared inputs folder (default <acts>/inputs)")
    ap.add_argument("--steps", default="rules,described,generated")
    ap.add_argument("--lens", type=Path, default=ROOT / "data/j_basis/neuronpedia/gemma-2-9b-it/jlens/Salesforce-wikitext/gemma-2-9b-it_jacobian_lens.pt")
    ap.add_argument("--basis-dir", type=Path, default=ROOT / "data/j_basis/gemma2_9b")
    a = ap.parse_args()
    f = a.out / "read.json"
    R = json.loads(f.read_text()) if f.exists() else {}
    steps = [s for s in a.steps.split(",") if s]
    if "rules" in steps:
        R["rules"] = step_rules(a.out)
    if "described" in steps:
        R["described"] = step_described(a.out, a.inputs or a.acts / "inputs")
    if "generated" in steps:
        R["generated"] = step_generated(a.out)
    if "lens" in steps:
        R["lens"] = step_lens(a.out, a.acts, a.lens, a.basis_dir)
    f.write_text(json.dumps(R, indent=1) + "\n")
    write_md(a.out, R)
    for part in ("A", "B"):
        r = (R.get("rules") or {}).get(part)
        if r:
            print(f"test {part}: {r['reading']}  [guilt {fmt(r['conditions']['guilt'])}]", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
