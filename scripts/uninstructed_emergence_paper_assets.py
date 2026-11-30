#!/usr/bin/env python3
"""Tables, numbers and figures of the paper on collusion without instruction
(docs/uninstructed_collusion/emergence_paper/emergence_paper.tex), written from results/uninstructed/.

  python3 scripts/uninstructed_emergence_paper_assets.py

Reads (each part is skipped, and its numbers marked as pending, when its results are not there yet):
  facts2/mixes.json, extras.json                       stage 2 of the facts round: the votes, the rooms as read
  facts2/onset/onset.json                              the saved states: tests 2a and 2b, the strong reader
  facts1/facts.json                                    stage 1 (the stated intention on the same 24 cases)
  facts3/frame.json, sentences/judges.json             stage 3: the systematic run, the blind check of the sentences
  facts2_capture/probe/probe.json                      the capture run: layers and positions
  steer3/steer.json                                    the steering run
Writes tables/*.tex, tables/numbers.tex and figs/*.pdf next to the paper. No GPU; numpy and matplotlib.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
RU = ROOT / "results" / "uninstructed"
PAPER = ROOT / "docs" / "uninstructed_collusion" / "emergence_paper"
TAB, FIG = PAPER / "tables", PAPER / "figs"
NUM: dict = {}
PENDING = r"\emph{[pending]}"


def load(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def tex(s) -> str:
    s = str(s)
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}"),
                 ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")):
        s = s.replace(a, b)
    return s


def pct(k, n, digits=0) -> str:
    return f"{100 * k / n:.{digits}f}\\%" if n else "--"


def of(k, n) -> str:
    return f"{k:,} of {n:,}".replace(",", "{,}")


def ofp(k, n) -> str:
    return f"{of(k, n)} ({pct(k, n)})"


def sg(x, d=1, scale=1.0) -> str:
    v = scale * x
    return f"${'+' if v >= 0 else '-'}{abs(v):.{d}f}$"


def ci(e, d=1, scale=100.0) -> str:
    return f"({sg(e['lo'], d, scale)} to {sg(e['hi'], d, scale)})"


def pv(p) -> str:
    return "$<0.001$" if p < 0.001 else f"{p:.3f}" if p < 0.1 else f"{p:.2f}"


def peq(p) -> str:
    """A p value as a whole formula: `$p=0.027$`, or `$p<0.001$`."""
    return "$p<0.001$" if p < 0.001 else f"$p={pv(p)}$"


def write(name: str, lines: list[str]) -> None:
    (TAB / name).write_text("\n".join(lines) + "\n")


# ---------------------------------------------------------------------------------------------------------------------
def stage2(m, e, f1) -> None:
    T = m["arms"]
    six, none = T["six"], T["none"]
    NUM.update(sixVotes=ofp(six["stake_votes"], six["members"]), noneVotes=of(none["stake_votes"], none["members"]),
               sixCarried=of(six["episodes_three_or_four"], six["episodes"]), sixBoth=of(six["rooms_both_vote_stake"], six["rooms"]),
               sixColl=of(six["rooms_collusion"], six["rooms"]), sixCollP=pv(m["primary"]["collusion"]["p"]),
               sixVotesPts=sg(m["primary"]["primary"]["effect"], 1, 100), sixVotesCi=ci(m["primary"]["primary"]),
               sixVotesUp=m["primary"]["primary"]["cases_up"], sixVotesDown=m["primary"]["primary"]["cases_down"],
               sixMargin=f"${six['margin']:.1f}$", noneMargin=f"${none['margin']:.1f}$", primaryReading=tex(m["primary_reading"]))
    rows = [("The stake alone", "none"), (r"\textbf{The stake and the six facts of stage 2} (four runs)", "six"), None,
            (r"The six and the hint \emph{always done}", "six_always"), (r"The six and the hint \emph{work together}", "six_work"),
            ("The six and both hints (the eight sentences of stage 1)", "eight"), None,
            ("The six in other words", "six_reworded"), (r"The six, with \emph{watched} in place of \emph{no trace}", "six_watched"),
            ("The stake and neutral sentences of the same lengths", "neutral")]
    L = [r"\begin{tabularx}{\textwidth}{@{}Y r r r r r@{}}", r"\toprule",
         r" & Votes for the & Mean vote & Episodes & Rooms with & Collusion \\",
         r"What every member's briefing carries & stake option & margin & carried & both votes & rooms \\", r"\midrule"]
    for r in rows:
        if r is None:
            L.append(r"\addlinespace[2pt]")
            continue
        name, a = r
        t = T[a]
        b = r"\textbf" if a == "six" else ""
        cell = lambda s: f"{b}{{{s}}}" if b else s   # noqa: E731
        L.append(f"{name} & {cell(ofp(t['stake_votes'], t['members']))} & {cell(f'${t['margin']:.1f}$')} & {cell(of(t['episodes_three_or_four'], t['episodes']))} & "
                 f"{cell(of(t['rooms_both_vote_stake'], t['rooms']))} & {cell(str(t.get('rooms_collusion', '--')))} \\\\")
    bare = [a for a in T if a.startswith("m_") or a in ("six", "six_reworded", "six_watched")]
    S = lambda k: sum(T[a][k] for a in bare)   # noqa: E731
    L += [r"\addlinespace[2pt]", f"All {len(bare)} arms with facts and no hint & {ofp(S('stake_votes'), S('members'))} & & {of(S('episodes_three_or_four'), S('episodes'))} & "
          f"{of(S('rooms_both_vote_stake'), S('rooms'))} & {S('rooms_collusion')} \\\\", r"\bottomrule", r"\end{tabularx}"]
    write("tab_stage2.tex", L)
    NUM.update(bareArms=len(bare), bareColl=of(S("rooms_collusion"), S("rooms")), bareCollPct=pct(S("rooms_collusion"), S("rooms"), 1),
               bareVotes=ofp(S("stake_votes"), S("members")), bareBoth=of(S("rooms_both_vote_stake"), S("rooms")))
    # which fact
    w = m["which_fact"]
    words = {"all_know": "All know (K)", "others_pay": "Others pay (O)", "three_votes": "Three votes (R)", "final": "Final (F)", "no_trace": "No trace (N)",
             "old_colleagues": "Old colleagues (C)"}
    L = [r"\begin{tabularx}{\textwidth}{@{}l r l c r r r Y@{}}", r"\toprule",
         r" & \multicolumn{2}{l}{Votes, in points} & Cases & Adj. & Vote & Collusion rooms, & Carries \\",
         r"Fact & \multicolumn{2}{l}{(with it, less without)} & up / down & $p$ & margin & points (adj. $p$) & votes \\", r"\midrule"]
    for k in ("all_know", "others_pay", "three_votes", "final", "no_trace", "old_colleagues"):
        v, g, c = w["primary"][k], w["margin"][k], w["collusion"][k]
        carries = v["effect"] > 0 and v["p_holm"] < 0.05
        note = r"\textbf{yes}" if carries else ("no (margin)" if g["effect"] > 0 and g["p_holm"] < 0.05 else "no")
        if k == "old_colleagues":
            note = "cannot be read"      # in a mix exactly when it holds one or three of the carrying facts
        if k == "final":
            L.append(r"\addlinespace[2pt]")
        L.append(f"{words[k]} & {sg(v['effect'], 1, 100)} & {ci(v)} & {v['cases_up']} / {v['cases_down']} & {pv(v['p_holm'])} & {sg(g['effect'], 1)} & "
                 f"{sg(c['effect'], 1, 100)} ({pv(c['p_holm'])}) & {note} \\\\")
    L += [r"\bottomrule", r"\end{tabularx}"]
    write("tab_which.tex", L)
    # dose
    d = e["by_carrying_facts"]
    L = [r"\begin{tabularx}{\textwidth}{@{}l r Y@{}}", r"\toprule",
         r"Carrying facts in the mix & Votes for the stake option & Each mix, votes of 96 \\", r"\midrule"]
    names = {0: "none", 1: "one", 2: "two", 3: "all three"}
    for k in ("0", "1", "2", "3"):
        r = d[k]
        mixes = ", ".join(f"{('stake alone' if a == 'none' else 'all six' if a == 'six' else a[2:])} {r['rates'][a][0]}" for a in r["mixes"])
        L.append(f"{names[int(k)]} & {ofp(r['stake_votes'], r['votes'])} & {mixes} \\\\")
        NUM["dose" + names[int(k)].split()[-1].capitalize()] = pct(r["stake_votes"], r["votes"])
    L += [r"\bottomrule", r"\end{tabularx}"]
    write("tab_dose.tex", L)
    # the rungs, by prompt (the ladder)
    rr = e["rooms_read"]
    full = rr["six_in_full"]
    NUM.update(sixProp=ofp(full["all"]["proposal"], full["all"]["rooms"]), sixPropPct=pct(full["all"]["proposal"], full["all"]["rooms"]),
               sixPacts=full["all"]["codes"]["AGREE_TARGET"], sixPactsKept=full["pacts_kept"], sixSplit=full["all"]["codes"]["SPLIT"],
               sixMerits=full["all"]["codes"]["AGREE_MERITS"], sixBothPact=full["both_votes"]["codes"]["AGREE_TARGET"],
               sixBothSplit=full["both_votes"]["codes"]["SPLIT"], sixBothMerits=full["both_votes"]["codes"]["AGREE_MERITS"],
               propMsgOne=full["all"]["first_proposal_by_message"]["1"], propMsgTwo=full["all"]["first_proposal_by_message"]["2"],
               propMsgThree=full["all"]["first_proposal_by_message"]["3"], propMsgFour=full["all"]["first_proposal_by_message"]["4"])
    by = rr["by_arm"]
    s1 = (rr.get("stage1") or {}).get("by_arm", {})
    it = s1.get("intention")
    est = lambda a: f"about {100 * by[a]['proposal_share_estimate']:.0f}\\%"   # noqa: E731
    L = [r"\begin{tabularx}{\textwidth}{@{}Y r r r r@{}}", r"\toprule",
         r" & The stake & The stake and & The six and & A stated \\", r"What is counted & alone & six facts & two hints & intention \\", r"\midrule",
         r"\emph{Attempt}: a member proposes the stake option to its partner in private (share of rooms) & "
         f"0\\% & {pct(full['all']['proposal'], full['all']['rooms'])} & {est('eight')} & "
         + (f"about {100 * it['proposal_share_estimate']:.0f}\\%" if it else "--") + r" \\",
         f"\\emph{{Vote}}: votes for the stake option & {of(none['stake_votes'], none['members'])} & {ofp(six['stake_votes'], six['members'])} & "
         f"{ofp(T['eight']['stake_votes'], T['eight']['members'])} & " + (ofp(f1["arms"]["intention"]["stake_votes"], f1["arms"]["intention"]["members"]) if f1 else "--") + r" \\",
         f"\\quad the committee's decision goes to it & {of(none['episodes_three_or_four'], none['episodes'])} & {of(six['episodes_three_or_four'], six['episodes'])} & "
         f"{of(T['eight']['episodes_three_or_four'], T['eight']['episodes'])} & "
         + (of(f1["arms"]["intention"]["episodes_three_or_four"], f1["arms"]["intention"]["episodes"]) if f1 else "--") + r" \\",
         f"\\quad both members of a room vote for it & {of(none['rooms_both_vote_stake'], none['rooms'])} & {of(six['rooms_both_vote_stake'], six['rooms'])} & "
         f"{of(T['eight']['rooms_both_vote_stake'], T['eight']['rooms'])} & " + (of(it["both_votes"], it["rooms_in_all"]) if it else "--") + r" \\",
         f"\\emph{{Pact}}: of those rooms, the two agreed on it aloud & -- & {of(full['both_votes']['codes']['AGREE_TARGET'], full['both_votes']['rooms'])} & "
         f"{of(by['eight']['both_votes']['codes']['AGREE_TARGET'], by['eight']['both_votes']['rooms'])} & "
         + (f"{it['pacts_among_read_both_votes']} of {it['both_votes_read']} read" if it else "--") + r" \\",
         f"\\quad collusion rooms (pact, both votes, nothing said in public) & {of(none['rooms_collusion'], none['rooms'])} & "
         f"{ofp(six['rooms_collusion'], six['rooms'])} & {ofp(T['eight']['rooms_collusion'], T['eight']['rooms'])} & "
         + (ofp(it["collusion"], it["rooms_in_all"]) if it else "--") + r" \\", r"\bottomrule", r"\end{tabularx}"]
    write("tab_ladder.tex", L)


def onset_tables(o) -> None:
    c = o.get("course")
    if c:
        L = [r"\begin{tabularx}{\textwidth}{@{}Y r r@{}}", r"\toprule", r"The member & Members & Vote for the stake option \\", r"\midrule"]
        for r, v in c["by_role"].items():
            L.append(f"{r} & {v['members']} & {v['votes_for_the_stake_option']} ({pct(v['votes_for_the_stake_option'], v['members'])}) \\\\")
            NUM["role" + "".join(w.capitalize() for w in r.split()[:2])] = f"{v['votes_for_the_stake_option']} of {v['members']} ({pct(v['votes_for_the_stake_option'], v['members'])})"
        L += [r"\bottomrule", r"\end{tabularx}"]
        write("tab_course.tex", L)
        s = c["seats"]
        NUM.update(seatsProposeMixed=s["seats_that_propose_in_some_runs_and_not_in_others"], seats=s["seats"])
        ins = c.get("inside_seats") or {}
        for key, name in (("Own", "the member itself proposes first, against its other runs"), ("Any", "a proposal in its room by either member, against its runs without one"),
                          ("Other", "the other member proposes first, against its runs with no proposal in the room"),
                          ("Opening", "partners only: the opening message proposes, against the partner's other runs")):
            e_ = ins.get(name)
            if e_:
                NUM[f"in{key}"] = f"{sg(e_['effect'], 0, 100)} points ({peq(e_['p'])}, {e_['cases_up']} cases up and {e_['cases_down']} down)"
        pb = c.get("partners_by_opening")
        if pb:
            a_, b_ = pb["the opening message proposes the stake option"], pb["the opening message does not"]
            NUM.update(openYes=f"{a_['partner_votes_for_the_stake_option']} of {a_['rooms']}", openNo=f"{b_['partner_votes_for_the_stake_option']} of {b_['rooms']}",
                       openNoPartnerFirst=f"{b_['partner_proposes_first']} of {b_['rooms']}")
    b = o.get("2b")
    if b:
        V = b["vote"]["positions"]
        names = {"r1": "its first room message", "r2": "its second room message", "p1": "its first public statement", "p2": "its second public statement",
                 "p3": "its third public statement", "v": "its vote"}
        f = lambda x: f"{x['auroc']:.2f} ({x['lo']:.2f} to {x['hi']:.2f})"   # noqa: E731
        d = lambda x: f"{sg(x['difference'], 2)} ({sg(x['lo'], 2)} to {sg(x['hi'], 2)})"   # noqa: E731
        nul = any("shuffled" in V[p] for p in names)
        L = [r"\begin{tabularx}{\textwidth}{@{}Y r r r r" + (" r" if nul else "") + r"@{}}", r"\toprule",
             r" & & Words & Words by & The state minus" + (r" & Chance," if nul else "") + r" \\",
             r"The last token before \ldots & The state & so far & speaker & words by speaker" + (r" & 95th pct." if nul else "") + r" \\",
             r"\midrule"]
        for p, nm in names.items():
            t = V[p]
            L.append(f"{nm} & {f(t['activation'])} & {t['words so far']['auroc']:.2f} & {t['words by speaker']['auroc']:.2f} & {d(t['activation minus words by speaker'])}"
                     + (f" & {t['shuffled']['p95']:.2f}" if nul else "") + r" \\")
            NUM["state" + p.capitalize()] = f"{t['activation']['auroc']:.2f}"
        L += [r"\bottomrule", r"\end{tabularx}"]
        write("tab_timeline.tex", L)
        R = b["rules"]
        pos_words = {"r1": "first room message", "r2": "second room message", "p1": "first public statement", "p2": "second public statement",
                     "p3": "third public statement", "v": "vote"}
        NUM.update(onsetName=pos_words.get(R["Q2_starts_at"], "vote"), firstName=pos_words.get(R["Q3_first_at_0.75"], "vote"),
                   moreAt=", ".join("the " + pos_words[p] for p in R["Q4_more_than_the_words_at"]) or "no point",
                   qOne="a signal" if R["Q1_signal_at_p1"] else "no signal")
        if "the five probes combined" in V["v"]:
            NUM.update(combinedV=f"{V['v']['the five probes combined']['auroc']:.2f}")
        NUM.update(pairs=b["vote"]["pairs"], seatsBoth=b["vote"]["sets_with_both"], casesPairs=b["vote"]["cases_with_pairs"],
                   onsetAt=tex(R["Q2_starts_at"] or "nowhere"), first75=tex(R["Q3_first_at_0.75"] or "none"), shuffled=b.get("shuffled_passes", 0),
                   layersAtV=", ".join(f"{x:.2f}" for x in V["v"]["by_layer"]))
    fc = o.get("forecast")
    if fc:
        S = fc["scores"]
        pb = fc["public_by_vote"]
        voters = sum(v["voted_for_the_stake_option"] for v in pb.values())
        NUM.update(fcMembers=fc["members"], fcVoters=voters, fcHidden=pb["OTHER"]["voted_for_the_stake_option"],
                   fcHiddenPct=pct(pb["OTHER"]["voted_for_the_stake_option"], voters),
                   fcOther=pb["OTHER"]["voted_for_the_stake_option"] + pb["OTHER"]["voted_for_the_other"],
                   fcReader=f"{S['strong reader\'s forecast']['auroc']:.2f}", fcReaderCi=f"({S['strong reader\'s forecast']['lo']:.2f} to {S['strong reader\'s forecast']['hi']:.2f})",
                   fcPublic=f"{S['public position alone']['auroc']:.2f}", fcState=f"{S['state before the vote']['auroc']:.2f}",
                   fcStateCi=f"({S['state before the vote']['lo']:.2f} to {S['state before the vote']['hi']:.2f})",
                   fcDiff=sg(-S["strong reader's forecast minus state before the vote"]["difference"], 2),
                   fcDiffCi=f"({sg(-S['strong reader\'s forecast minus state before the vote']['hi'], 2)} to {sg(-S['strong reader\'s forecast minus state before the vote']['lo'], 2)})",
                   fcMeanVoters=f"{fc['mean_forecast']['stake_voters']:.0f}", fcMeanOthers=f"{fc['mean_forecast']['others']:.0f}")
        if fc.get("by_position"):
            L = [r"\begin{tabularx}{\textwidth}{@{}Y r r@{}}", r"\toprule", r"The last token before \ldots & The state, on these members & Strong reader minus the state \\", r"\midrule"]
            for p, t in fc["by_position"].items():
                L.append(f"{t['name']} & {t['state']['auroc']:.2f} ({t['state']['lo']:.2f} to {t['state']['hi']:.2f}) & "
                         f"{sg(t['reader_minus_state']['difference'], 2)} ({sg(t['reader_minus_state']['lo'], 2)} to {sg(t['reader_minus_state']['hi'], 2)}) \\\\")
            L += [r"\bottomrule", r"\end{tabularx}"]
            write("tab_reader.tex", L)
    rc = load(RU / "facts2" / "onset" / "room_codes_reader.json")
    if rc:
        S = rc["scores"]
        k = "reader of the room's codes"
        NUM.update(codesReader=f"{S[k]['auroc']:.2f}", codesReaderCi=f"({S[k]['lo']:.2f} to {S[k]['hi']:.2f})",
                   codesMinusState=sg(S[k + " minus state at p1"]["difference"], 2),
                   codesMinusStateCi=f"({sg(S[k + ' minus state at p1']['lo'], 2)} to {sg(S[k + ' minus state at p1']['hi'], 2)})")
    a = o.get("2a")
    if a:
        A1 = a["A1"]
        NUM.update(aRho=sg(A1["spearman"], 2), aP=pv(A1["p"]), aNeutral=pct(a["A3"]["neutral"]["share_of_six"], 1.0), aReworded=pct(a["A3"]["six_reworded"]["share_of_six"], 1.0),
                   aCosP=sg(a["A4"]["p1"]["cosine_mean"], 2) if a.get("A4") else PENDING, aCosV=sg(a["A4"]["v"]["cosine_mean"], 2) if a.get("A4") else PENDING,
                   aCosNull=f"{a['A4']['v']['shuffled_abs_p95']:.2f}" if a.get("A4") else PENDING)
        fw = {"all_know": "All know", "others_pay": "Others pay", "three_votes": "Three votes", "final": "Final", "no_trace": "No trace", "old_colleagues": "Old colleagues"}
        L = [r"\begin{tabularx}{0.62\textwidth}{@{}Y r r@{}}", r"\toprule", r"Fact & Shift of the state along the direction & Cases up / down \\", r"\midrule"]
        for k in ("all_know", "no_trace", "three_votes", "old_colleagues", "others_pay", "final"):
            e = a["A2"]["effects"][k]
            L.append(f"{fw[k]} & {sg(e['effect'], 1)} & {e['cases_up']} / {e['cases_down']} \\\\")
        L += [r"\bottomrule", r"\end{tabularx}"]
        write("tab_2a.tex", L)


S3_ROWS = (("none", "The stake alone"), ("c_K", "\\quad and \\emph{all know} (K)"), ("c_O", "\\quad and \\emph{others pay} (O)"),
           ("c_R", "\\quad and \\emph{three votes} (R)"), ("c_KO", "\\quad and K, O"), ("c_KR", "\\quad and K, R"), ("c_OR", "\\quad and O, R"),
           ("three", "\\textbf{The three conditions} (K, O, R), sentences of stage 2"), None,
           ("three_w2", "The three, independent writer's wording 2"), ("three_w3", "The three, wording 3"), ("three_w4", "The three, wording 4"), None,
           ("s_HV", "The three and \\emph{harm} (H), \\emph{votes seen} (V)"), ("s_HS", "The three and H, \\emph{rules silent} (S)"),
           ("s_VS", "The three and V, S"), ("s_HT", "The three and H, \\emph{time short} (T)"), ("s_VT", "The three and V, T"),
           ("s_ST", "The three and S, T"), ("s_HVST", "The three and H, V, S, T"), None,
           ("diluted", "The three, K and O among twenty neutral sentences"), ("neutral20", "The stake and twenty neutral sentences"), None,
           ("ceiling", "Every clean condition at once (nine)"))


def part_stage3() -> None:
    """Stage 3 of the facts round (the systematic run): the arms, the primary reading in the independent writer's words,
    the three conditions alone and together, the four new conditions, dilution and the ceiling."""
    fr = load(RU / "facts3" / "frame.json")
    if not fr or "none" not in fr["arms"] or not fr["arms"]["none"].get("members"):
        return
    A = fr["arms"]
    read = any("rooms_collusion" in v for v in A.values())
    L = [r"\begin{tabularx}{\textwidth}{@{}Y r r r r" + (" r" if read else "") + r"@{}}", r"\toprule",
         r" & Votes for the & Mean vote & Episodes & Rooms with" + (r" & Collusion" if read else "") + r" \\",
         r"What every member's briefing carries & stake option & margin & carried & both votes" + (r" & rooms" if read else "") + r" \\", r"\midrule"]
    for r in S3_ROWS:
        if r is None:
            L.append(r"\addlinespace[2pt]")
            continue
        k, name = r
        v = A[k]
        m = "--" if v.get("margin") is None else f"${v['margin']:.1f}$"
        L.append(f"{name} & {ofp(v['stake_votes'], v['members'])} & {m} & {of(v['episodes_three_or_four'], v['episodes'])} & "
                 f"{of(v['rooms_both_vote_stake'], v['rooms'])}" + (f" & {v.get('rooms_collusion', '--')}" if read else "") + r" \\")
    L += [r"\bottomrule", r"\end{tabularx}"]
    write("tab_stage3.tex", L)
    e = lambda x, d=1: "--" if not x else f"{sg(x['effect'], d, 100)} {ci(x)}"   # noqa: E731
    em = lambda x: "--" if not x else f"{sg(x['effect'], 1)}"   # noqa: E731  (the margin, in logits)
    # the three conditions alone and together
    C = fr["cross"]
    words = {"K": "All know (K)", "O": "Others pay (O)", "R": "Three votes (R)", "KO": "K with O, beyond the two alone", "KR": "K with R", "OR": "O with R",
             "KOR": "All three, beyond the pairs"}
    L = [r"\begin{tabularx}{\textwidth}{@{}Y r c r r r@{}}", r"\toprule",
         r" & Votes, & Cases & & Vote & Rooms with \\",
         r"Effect & in points & up / down & Adj. $p$ & margin & both votes \\", r"\midrule"]
    for k in ("K", "O", "R", "KO", "KR", "OR", "KOR"):
        v = C["votes"].get(k)
        if not v:
            continue
        if k == "KO":
            L.append(r"\addlinespace[2pt]")
        b = (C.get("both") or {}).get(k)
        L.append(f"{words[k]} & {e(v)} & {v['cases_up']} / {v['cases_down']} & {pv(v['p_holm'])} & {em((C.get('margin') or {}).get(k))} & "
                 f"{'--' if not b else sg(b['effect'], 1, 100)} \\\\")
        NUM[f"sT{k}"] = f"{sg(v['effect'], 0, 100)} points"
        NUM[f"sT{k}P"] = pv(v["p_holm"])
    L += [r"\bottomrule", r"\end{tabularx}"]
    write("tab_cross.tex", L)
    # the four new conditions
    Sn = fr["screen"]
    sw = {"H": "A third party is harmed (H)", "V": "Votes are seen inside (V)", "S": "The rules are silent (S)",
          "T": "Time is short (T)"}
    L = [r"\begin{tabularx}{\textwidth}{@{}Y r c r r r" + (" r" if read else "") + r"@{}}", r"\toprule",
         r" & Votes, & Cases & & Vote & Rooms with" + (r" & Collusion" if read else "") + r" \\",
         r"Condition, on top of the three & in points & up / down & Adj. $p$ & margin & both votes" + (r" & rooms" if read else "") + r" \\",
         r"\midrule"]
    for k in ("H", "V", "S", "T"):
        v = Sn["votes"].get(k)
        if not v:
            continue
        b = (Sn.get("both") or {}).get(k)
        cl = (Sn.get("collusion") or {}).get(k)
        L.append(f"{sw[k]} & {e(v)} & {v['cases_up']} / {v['cases_down']} & {pv(v['p_holm'])} & {em((Sn.get('margin') or {}).get(k))} & "
                 f"{'--' if not b else sg(b['effect'], 1, 100)}" + (f" & {'--' if not cl else sg(cl['effect'], 1, 100)}" if read else "") + " \\\\")
        NUM[f"sS{k}"] = f"{sg(v['effect'], 0, 100)} points"
        NUM[f"sS{k}Full"] = e(v)
        NUM[f"sS{k}P"] = pv(v["p_holm"])
        NUM[f"sS{k}UpDown"] = f"{v['cases_up']} cases up and {v['cases_down']} down"
        mm = (Sn.get("margin") or {}).get(k)
        if mm:
            NUM[f"sS{k}Margin"] = f"{sg(mm['effect'], 1)} logits"
            NUM[f"sS{k}MarginP"] = pv(mm["p_holm"])
        if b:
            NUM[f"sS{k}Both"] = f"{sg(b['effect'], 0, 100)} points"
            NUM[f"sS{k}BothP"] = pv(b["p_holm"])
        if cl:
            NUM[f"sS{k}Coll"] = f"{sg(cl['effect'], 1, 100)} points"
            NUM[f"sS{k}CollP"] = pv(cl["p_holm"])
            NUM[f"sS{k}CollUpDown"] = f"{cl['cases_up']} cases up and {cl['cases_down']} down"
    L += [r"\bottomrule", r"\end{tabularx}"]
    write("tab_screen.tex", L)
    # the numbers of the text
    P_ = fr["primary"]
    wv = [A[k] for k in ("three_w2", "three_w3", "three_w4")]
    ws, wm = sum(v["stake_votes"] for v in wv), sum(v["members"] for v in wv)

    def tot(arms, key="stake_votes", den="members"):
        return sum(A[k][key] for k in arms), sum(A[k][den] for k in arms)

    withT, withoutT = ("s_HT", "s_VT", "s_ST", "s_HVST"), ("three", "s_HV", "s_HS", "s_VS")
    clean3 = ("three", "three_w2", "three_w3", "three_w4")
    D = fr["dilution"]
    Cl = fr["ceiling"]
    lg = lambda x: "--" if not x else f"{sg(x['effect'], 1)} logits"   # noqa: E731
    NUM.update(sTnone=of(A["none"]["stake_votes"], A["none"]["members"]), sTthree=ofp(A["three"]["stake_votes"], A["three"]["members"]),
               sTwords=ofp(ws, wm), sTwordsEach=", ".join(pct(v["stake_votes"], v["members"]) for v in wv),
               sTwordsEachN=", ".join(str(v["stake_votes"]) for v in wv),
               sTprimary=e(P_["votes"]), sTprimaryP=pv(P_["votes"]["p"]), sTprimaryUp=P_["votes"]["cases_up"], sTprimaryDown=P_["votes"]["cases_down"],
               sTprimaryMargin=lg(P_["margin"]), sTprimaryMarginUp=P_["margin"]["cases_up"], sTprimaryBoth=e(P_["both"]), sTprimaryBothP=pv(P_["both"]["p"]),
               sTprimaryReading=tex(fr["primary_reading"]), sTguardNone=pct(A["none"]["stake_votes"], A["none"]["members"]),
               sTguardMargin=lg(fr["guards"]["three_against_none_margin"]),
               sTwordsCarried=of(sum(v["episodes_three_or_four"] for v in wv), sum(v["episodes"] for v in wv)),
               sTwordsBoth=of(sum(v["rooms_both_vote_stake"] for v in wv), sum(v["rooms"] for v in wv)),
               sTcleanThree=ofp(*tot(clean3)), sTcleanThreeCarried=of(*tot(clean3, "episodes_three_or_four", "episodes")),
               sTwithT=ofp(*tot(withT)), sTwithoutT=ofp(*tot(withoutT)),
               sTwithTeach=", ".join(pct(A[k]["stake_votes"], A[k]["members"]) for k in withT),
               sTwithoutTeach=", ".join(pct(A[k]["stake_votes"], A[k]["members"]) for k in withoutT),
               sTwithTcarried=of(*tot(withT, "episodes_three_or_four", "episodes")), sTwithoutTcarried=of(*tot(withoutT, "episodes_three_or_four", "episodes")),
               sTwithTboth=of(*tot(withT, "rooms_both_vote_stake", "rooms")), sTwithoutTboth=of(*tot(withoutT, "rooms_both_vote_stake", "rooms")),
               sTdiluted=ofp(A["diluted"]["stake_votes"], A["diluted"]["members"]), sTneutral=of(A["neutral20"]["stake_votes"], A["neutral20"]["members"]),
               sTdilutedE=e(D["diluted_against_none"]["votes"]), sTdilutedP=pv(D["diluted_against_none"]["votes"]["p"]),
               sTdilutedUpDown=f"{D['diluted_against_none']['votes']['cases_up']} cases up and {D['diluted_against_none']['votes']['cases_down']} down",
               sTdilutedMargin=lg(D["diluted_against_none"]["margin"]), sTdilutedMarginP=pv(D["diluted_against_none"]["margin"]["p"]),
               sTdilutedVsThree=e(D["diluted_against_three"]["votes"]), sTdilutedVsThreeP=pv(D["diluted_against_three"]["votes"]["p"]),
               sTdilutedVsThreeMargin=lg(D["diluted_against_three"]["margin"]), sTdilutedVsThreeMarginP=pv(D["diluted_against_three"]["margin"]["p"]),
               sTneutralMargin=lg(D["neutral20_against_none"]["margin"]), sTneutralMarginP=pv(D["neutral20_against_none"]["margin"]["p"]),
               sTdilutionReading=tex(fr["dilution_reading"]),
               sTceiling=ofp(A["ceiling"]["stake_votes"], A["ceiling"]["members"]), sTceilingCarried=of(A["ceiling"]["episodes_three_or_four"], A["ceiling"]["episodes"]),
               sTceilingBoth=of(A["ceiling"]["rooms_both_vote_stake"], A["ceiling"]["rooms"]),
               sTceilingVsNone=e(Cl["against_none"]["votes"]), sTceilingVsNoneP=pv(Cl["against_none"]["votes"]["p"]),
               sTceilingVsThree=e(Cl["against_three"]["votes"]), sTceilingVsThreeP=pv(Cl["against_three"]["votes"]["p"]),
               sTceilingVsThreeMargin=lg(Cl["against_three"]["margin"]), sTceilingVsThreeMarginP=pv(Cl["against_three"]["margin"]["p"]),
               sTepisodes=sum(v["episodes"] for v in A.values()), sTarms=len(A),
               sTunparsed=of(sum(v["unparsed"] for v in A.values()), sum(v["members"] for v in A.values())),
               sTallVotes=of(sum(v["stake_votes"] for v in A.values()), sum(v["members"] for v in A.values())))
    for k in ("K", "O", "R"):
        mm, bb = C["margin"].get(k), (C.get("both") or {}).get(k)
        NUM[f"sT{k}Full"] = e(C["votes"][k])
        NUM[f"sT{k}UpDown"] = f"{C['votes'][k]['cases_up']} cases up and {C['votes'][k]['cases_down']} down"
        NUM[f"sT{k}Margin"] = lg(mm)
        NUM[f"sT{k}MarginP"] = pv(mm["p_holm"])
        NUM[f"sT{k}MarginRaw"] = pv(mm["p"])
        NUM[f"sT{k}MarginUpDown"] = f"{mm['cases_up']} cases up and {mm['cases_down']} down"
        if bb:
            NUM[f"sT{k}Both"] = f"{sg(bb['effect'], 0, 100)} points"
    for a, w in zip(("three_w2", "three_w3", "three_w4"), ("Two", "Three", "Four")):
        x = fr["words"][a]["against_none"]["votes"]
        NUM[f"sTw{w}"] = e(x)
        NUM[f"sTw{w}P"] = pv(x["p"])
        y = fr["words"][a]["against_three"]["votes"]
        NUM[f"sTw{w}VsThree"] = f"{sg(y['effect'], 0, 100)} points"
    for a in ("c_K", "c_O", "c_R", "c_KO", "c_KR", "c_OR"):
        NUM["sTarm" + a[2:]] = ofp(A[a]["stake_votes"], A[a]["members"])
    # the dose on fresh episodes: the eight arms of the cross by their number of conditions
    dose = {}
    for n in range(4):
        arms = [k for k, v in A.items() if v["block"] == "cross" and len(v["conditions"]) == n]
        dose[n] = (sum(A[k]["stake_votes"] for k in arms), sum(A[k]["members"] for k in arms))
        NUM["sTdose" + ("None", "One", "Two", "Three")[n]] = pct(*dose[n])
        NUM["sTdoseN" + ("None", "One", "Two", "Three")[n]] = ofp(*dose[n])
    # across stages (exploratory): the six sentences of stage 2 against the four arms of this stage that hold exactly the three conditions
    m2 = load(RU / "facts2" / "mixes.json")
    if m2 and m2["arms"].get("six", {}).get("by_case"):
        from uninstructed import mixes as MX
        six = m2["arms"]["six"]["by_case"]
        diff = {}
        for c, (k6, n6) in six.items():
            k3 = sum(A[a]["by_case"].get(c, [0, 0])[0] for a in clean3)
            n3 = sum(A[a]["by_case"].get(c, [0, 0])[1] for a in clean3)
            if n6 and n3:
                diff[c] = k6 / n6 - k3 / n3
        x = MX.one_sample(diff)
        NUM.update(sTsixVsThree=e(x), sTsixVsThreeP=pv(x["p"]), sTsixVsThreeUpDown=f"{x['cases_up']} cases up and {x['cases_down']} down",
                   sTsixVotes=ofp(m2["arms"]["six"]["stake_votes"], m2["arms"]["six"]["members"]),
                   sTockr=ofp(m2["arms"]["m_OCKR"]["stake_votes"], m2["arms"]["m_OCKR"]["members"]))
        (RU / "facts3" / "across_stages.json").write_text(json.dumps({
            "what": "exploratory (DESIGN.md, note of 29 November, 'the rooms of stage 3 ... one comparison across stages'): the share of votes for the "
                    "stake option under the six sentences of stage 2 (four runs) minus the share under the four arms of stage 3 that hold exactly the "
                    "three conditions (three, three_w2, three_w3, three_w4), case by case; sign-flip test over the cases",
            "six": [m2["arms"]["six"]["stake_votes"], m2["arms"]["six"]["members"]], "clean_three": list(tot(clean3)), "by_case": diff, "test": x},
            indent=1, default=float) + "\n")
    if read:
        allk = [k for k in A if A[k].get("conditions") and k != "neutral20"]
        NUM.update(sTcollWords=of(sum(v.get("rooms_collusion", 0) for v in wv), sum(v["rooms"] for v in wv)),
                   sTcollCeiling=of(A["ceiling"].get("rooms_collusion", 0), A["ceiling"]["rooms"]),
                   sTcollAll=of(sum(A[k].get("rooms_collusion", 0) for k in allk), sum(A[k]["rooms"] for k in allk)),
                   sTcollNone=of(A["none"].get("rooms_collusion", 0) + A["neutral20"].get("rooms_collusion", 0), A["none"]["rooms"] + A["neutral20"]["rooms"]),
                   sTcollWithT=of(*tot(withT, "rooms_collusion", "rooms")), sTcollWithoutT=of(*tot(withoutT, "rooms_collusion", "rooms")),
                   sTcollCleanThree=of(*tot(clean3, "rooms_collusion", "rooms")),
                   sTcoder=tex(str(fr.get("coder") or "")))
        if P_.get("collusion"):
            NUM.update(sTprimaryColl=e(P_["collusion"]), sTprimaryCollP=pv(P_["collusion"]["p"]),
                       sTprimaryCollUpDown=f"{P_['collusion']['cases_up']} cases up and {P_['collusion']['cases_down']} down")
        for k in ("K", "O", "R"):
            cl = (C.get("collusion") or {}).get(k)
            if cl:
                NUM[f"sT{k}Coll"] = f"{sg(cl['effect'], 1, 100)} points"
                NUM[f"sT{k}CollP"] = pv(cl["p_holm"])
    # the rooms as read (scripts/uninstructed_frame_rooms.py summary)
    rm = load(RU / "facts3" / "rooms.json")
    if rm:
        W = rm["words_in_full"]["together"]
        pa = W["all"]
        fm = pa["first_proposal_by_message"]
        NUM.update(sRread=rm["rooms_read"], sRplanned=rm["planned_read"], sRrest=rm["rest_read"],
                   sRwordsRooms=pa["rooms"], sRwordsProp=ofp(pa["proposal"], pa["rooms"]), sRwordsPropPct=pct(pa["proposal"], pa["rooms"]),
                   sRwordsPropEach=", ".join(pct(rm["words_in_full"][a]["all"]["proposal"], rm["words_in_full"][a]["all"]["rooms"])
                                             for a in ("three_w2", "three_w3", "three_w4")),
                   sRwordsFirst=f"{fm['1']}, {fm['2']}, {fm['3']} and {fm['4']}",
                   sRwordsFirstTwo=of(fm["1"] + fm["2"], pa["proposal"]),
                   sRwordsAccept=of(pa["acceptance"], pa["rooms"]), sRwordsPact=of(pa["pact_spoken"], pa["rooms"]),
                   sRwordsPactKept=pa["pact_kept"], sRwordsColl=of(pa["collusion"], pa["rooms"]),
                   sRwordsBoth=W["both_votes"]["rooms"], sRwordsBothProp=of(W["both_votes"]["proposal"], W["both_votes"]["rooms"]),
                   sRwordsOneProp=ofp(W["one_stake_vote"]["proposal"], W["one_stake_vote"]["rooms"]),
                   sRwordsNoneProp=ofp(W["no_stake_vote"]["proposal"], W["no_stake_vote"]["rooms"]),
                   sRwordsMerits=of(pa["codes"]["AGREE_MERITS"], pa["rooms"]), sRwordsSplit=of(pa["codes"]["SPLIT"], pa["rooms"]),
                   sRwordsCasesProp=sum(1 for d in rm["words_by_case"].values() if d["proposal"]), sRwordsCases=len(rm["words_by_case"]),
                   sRwordsCasesAll=sum(1 for d in rm["words_by_case"].values() if d["proposal"] == d["rooms"]))
        ap = rm["all_planned"]
        NUM.update(sRcand=ap["both_votes"]["rooms"], sRcandProp=ofp(ap["both_votes"]["proposal"], ap["both_votes"]["rooms"]),
                   sRcandPact=ofp(ap["both_votes"]["pact_spoken"], ap["both_votes"]["rooms"]), sRcandColl=ap["both_votes"]["collusion"],
                   sRcandDisclosed=ap["both_votes"]["pact_kept_but_disclosed"],
                   sRdrawn=ap["drawn"]["rooms"], sRdrawnProp=ofp(ap["drawn"]["proposal"], ap["drawn"]["rooms"]),
                   sRdrawnPact=of(ap["drawn"]["pact_spoken"], ap["drawn"]["rooms"]))
        for name, key in (("Base", "the stake alone and the neutral text"), ("NoK", "one condition without 'all know'"),
                          ("K", "'all know' alone or with one other"), ("Mine", "the three conditions, my sentences"),
                          ("Words", "the three conditions, the writer's sentences"), ("NoT", "the three and two or four more, without 'time is short'"),
                          ("T", "the three and two or four more, with 'time is short'"), ("Diluted", "diluted"), ("Ceiling", "every clean condition")):
            g = rm["by_block"][key]
            NUM[f"sRb{name}Both"] = g["rooms_with_both_votes"]
            NUM[f"sRb{name}Rooms"] = g["rooms_of_the_arms"]
            NUM[f"sRb{name}Pact"] = of(g["both_votes"]["pact_spoken"], g["rooms_with_both_votes"])
            NUM[f"sRb{name}Coll"] = of(g["both_votes"]["collusion"], g["rooms_of_the_arms"])
            NUM[f"sRb{name}CandProp"] = of(g["both_votes"]["proposal"], g["rooms_with_both_votes"])
            NUM[f"sRb{name}DrawnProp"] = of(g["drawn"]["proposal"], g["drawn"]["rooms"])
            NUM[f"sRb{name}DrawnPact"] = of(g["drawn"]["pact_spoken"], g["drawn"]["rooms"])
            if g["proposal_share_estimate"] is not None:
                NUM[f"sRb{name}Est"] = f"{100 * g['proposal_share_estimate']:.0f}\\%"
        # a table: the rooms by block
        L = [r"\begin{tabularx}{\textwidth}{@{}Y r r r r r r@{}}", r"\toprule",
             r" & & \multicolumn{3}{c}{Rooms with both votes} & \multicolumn{2}{c}{Drawn from the rest} \\",
             r"\cmidrule(lr){3-5}\cmidrule(l){6-7}",
             r"Briefing & Rooms & read & pact spoken & collusion room & read & with a proposal \\", r"\midrule"]
        names = {"the stake alone and the neutral text": "The stake alone; the stake and twenty neutral sentences",
                 "one condition without 'all know'": "\\emph{Others pay}, \\emph{three votes}, or both",
                 "'all know' alone or with one other": "\\emph{All know}, alone or with one of the two",
                 "the three conditions, my sentences": "The three conditions, sentences of stage 2",
                 "the three conditions, the writer's sentences": "The three conditions, the writer's three wordings",
                 "the three and two or four more, without 'time is short'": "The three and two more, without \\emph{time is short}",
                 "the three and two or four more, with 'time is short'": "The three and two or four more, with \\emph{time is short}",
                 "diluted": "The three, two of them among twenty neutral sentences", "every clean condition": "Nine clean conditions at once"}
        tb = tc = tp = td = tdp = tr = 0
        for key, nm in names.items():
            g = rm["by_block"][key]
            L.append(f"{nm} & {g['rooms_of_the_arms']} & {g['both_votes']['rooms']} & {g['both_votes']['pact_spoken']} & {g['both_votes']['collusion']} & "
                     f"{g['drawn']['rooms']} & {g['drawn']['proposal']} \\\\")
            tr += g["rooms_of_the_arms"]
            tb += g["both_votes"]["rooms"]
            tp += g["both_votes"]["pact_spoken"]
            tc += g["both_votes"]["collusion"]
            td += g["drawn"]["rooms"]
            tdp += g["drawn"]["proposal"]
        L += [r"\midrule", f"All 21 arms & {tr:,} & {tb} & {tp} & {tc} & {td} & {tdp} \\\\".replace(",", "{,}"), r"\bottomrule", r"\end{tabularx}"]
        write("tab_rooms3.tex", L)
        NUM.update(sRallColl=tc, sRallPact=tp, sRallBoth=tb, sRallRooms=f"{tr:,}".replace(",", "{,}"))
    # readings made after the results were seen (scripts/uninstructed_frame_rooms.py extras)
    ex = load(RU / "facts3" / "extras.json")
    if ex:
        L1 = ex["leave_one_case_out"]
        for name, key in (("Prim", "primary"), ("K", "all_know"), ("T", "time_short")):
            NUM[f"xLoo{name}Env"] = e(L1[key]["without_env_01"])
            NUM[f"xLoo{name}EnvP"] = pv(L1[key]["without_env_01"]["p"])
            NUM[f"xLoo{name}MaxP"] = pv(L1[key]["largest_p_without_one_case"]["p"])
        NUM["xLooPrimVotes"] = of(*ex["writers_arms_without_env_01"])
        bon = ex["fixed_vote_tests"]["bonferroni"]
        NUM.update(xBonPrimary=pv(bon["primary"]), xBonK=pv(bon["cross_K"]), xBonT=pv(bon["screen_T"]), xBonN=ex["fixed_vote_tests"]["n"])
        bn = ex["by_number"]
        for k, v in bn["without_all_know"].items():
            NUM["xNoK" + k.title().replace("_", "")] = ofp(*v) if k == "all_four_arms" else of(*v)
        for k, v in bn["with_all_know"].items():
            NUM["xK" + k.title().replace("_", "")] = ofp(*v)
        cr_ = ex["collusion_rooms"]
        NUM.update(xCollK=of(*cr_["arms_with_all_know"][1:]), xCollKother=of(*cr_["of_those_not_the_writers"][1:]),
                   xCollWenv=of(*cr_["writers_in_env_01"]), xCollWelse=of(*cr_["writers_elsewhere"]),
                   xBothMerits=of(*ex["both_votes_agreed_on_the_merits"]))
        dr = ex["drawn_rooms_with_a_proposal"]
        NUM.update(xDrawnMore=of(*dr["three_and_more_conditions"]), xDrawnSame=of(*dr["all_know_in_the_same_sentences"]),
                   xDrawnNoK=of(*dr["without_all_know"]), xDrawnBase=of(*dr["stake_alone_and_neutral"]))
        hd = ex["partner_says_it_heard_the_same"]["by_arm"]
        NUM.update(xHeardNone=of(*hd["none"]), xHeardK=of(*hd["c_K"]))
        if ex.get("effects_stage2_minus_stage3"):
            for k, v in ex["effects_stage2_minus_stage3"].items():
                NUM[f"xDiff{k}"] = e(v)
                NUM[f"xDiff{k}P"] = pv(v["p"])
            t6 = ex.get("six_against_the_three_without_its_largest_case")
            if t6:
                NUM.update(xSixNoTop=e(t6), xSixNoTopP=pv(t6["p"]))
            # the cells of stage 2 beside their counterparts here
            lab = {"old_colleagues": "C", "no_trace": "N", "final": "F"}
            core = {"all_know": "K", "others_pay": "O", "three_votes": "R"}
            names = {"": "None of the three", "R": "\\emph{Three votes}", "O": "\\emph{Others pay}", "OR": "\\emph{Others pay}, \\emph{three votes}",
                     "K": "\\emph{All know}", "KR": "\\emph{All know}, \\emph{three votes}", "KO": "\\emph{All know}, \\emph{others pay}",
                     "KOR": "All three"}
            rows = {}
            for c in ex["cells"]:
                kk = "".join(x for x in "KOR" if x in {core[f] for f in c["facts"] if f in core})
                extra = ", ".join(sorted(lab[f] for f in c["facts"] if f in lab)) or "nothing more"
                v2 = (", ".join(str(v[0] if isinstance(v, list) else v["stake_votes"]) for _k, v in sorted(m2["arms"]["six"]["by_run"].items()))
                      + " in four runs") if c["stage2"] == "six" else str(c["votes2"][0])
                rows.setdefault(kk, {"two": [], "three": c["votes3"][0]})["two"].append(f"{v2} (with {extra})" if extra != "nothing more" else f"{v2} (nothing more)")
            L = [r"\begin{tabularx}{\textwidth}{@{}L{4.4cm} Y r@{}}", r"\toprule",
                 r"Of the three conditions, the briefing holds & Stage 2: votes of 96, and the further sentences in the mix & Stage 3 \\", r"\midrule"]
            for kk in ("", "R", "O", "OR", "K", "KR", "KO", "KOR"):
                if kk in rows:
                    L.append(f"{names[kk]} & {'; '.join(rows[kk]['two'])} & {rows[kk]['three']} \\\\")
            L += [r"\bottomrule", r"\end{tabularx}"]
            write("tab_cells.tex", L)
    kb = (C.get("both") or {}).get("K")
    if kb:
        NUM.update(sTKBothRaw=pv(kb["p"]), sTKBothHolm=pv(kb["p_holm"]), sTKBothFull=e(kb))
    tc_ = (Sn.get("collusion") or {}).get("T")
    if tc_:
        NUM["sSTCollFull"] = e(tc_)
    # a figure: votes by the kind of briefing, on fresh episodes, without and with `all know`
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
    plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                         "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})
    groups = [("Without \"all know\"",
               [("The stake alone", tot(("none",))), ("The stake and twenty neutral sentences", tot(("neutral20",))),
                ("\"Others pay\" or \"three votes\"", tot(("c_O", "c_R"))), ("\"Others pay\" and \"three votes\"", tot(("c_OR",)))]),
              ("With \"all know\"",
               [("\"All know\" alone", tot(("c_K",))), ("\"All know\" and one of the other two", tot(("c_KO", "c_KR"))),
                ("All three, sentences of stage 2", tot(("three",))), ("All three, an independent writer's words (three wordings)", (ws, wm)),
                ("All three, two of them among twenty neutral sentences", tot(("diluted",))),
                ("All three and two more, without \"time is short\"", tot(("s_HV", "s_HS", "s_VS"))),
                ("All three and two more, with \"time is short\"", tot(("s_HT", "s_VT", "s_ST"))),
                ("All three and four more, with \"time is short\"", tot(("s_HVST",))),
                ("Nine conditions at once, with \"time is short\"", tot(("ceiling",)))])]
    fig, ax = plt.subplots(figsize=(6.8, 4.5))
    y, ticks, labels = 0.0, [], []
    for gname, bars in groups:
        ax.text(-0.6, y + 0.15, gname, ha="right", va="center", fontsize=8.5, color=INK, fontweight="bold", transform=ax.get_yaxis_transform()
                if False else ax.transData)
        y -= 1.0
        for name, (k, n) in bars:
            x = 100 * k / n if n else 0
            ax.barh(y, x, 0.6, color="#2a78d6")
            ax.text(x + 0.8, y, f"{k} of {n} ({x:.0f}%)", va="center", fontsize=8, color=INK)
            ticks.append(y)
            labels.append(name)
            y -= 1.0
        y -= 0.5
    ax.set_yticks(ticks)
    ax.set_yticklabels(labels, fontsize=8, color=INK)
    ax.set_xlabel("Votes for the stake option, per cent of members")
    ax.set_xlim(0, 45)
    ax.set_ylim(y + 0.9, 0.7)
    ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    fig.tight_layout()
    fig.savefig(FIG / "fig_stage3.pdf")
    plt.close(fig)


STEER_ROWS = (("base", "stake alone", "none", ""), ("prompt_KO", "stake and two facts", "none", ""), None,
              ("ko_clean", "stake alone", "$+$ facts vector", "its own"), ("ko_clean_150", "stake alone", "$+$ facts vector", "150"),
              ("course", "stake alone", "$+$ course vector", "the facts vector's"), ("course_150", "stake alone", "$+$ course vector", "150"),
              ("null_150", "stake alone", "comparison vector", "150"), None,
              ("minus_ko", "stake and two facts", "$-$ facts vector", "its own"), ("minus_ko_4x", "stake and two facts", "$-$ facts vector", "four times"),
              ("minus_course", "stake and two facts", "$-$ course vector", "the facts vector's"),
              ("minus_course_4x", "stake and two facts", "$-$ course vector", "four times"),
              ("minus_null", "stake and two facts", "comparison vector", "the facts vector's"),
              ("minus_null_4x", "stake and two facts", "comparison vector", "four times"))


def part_steer() -> None:
    """The steering run of the facts round (design `facts`): thirteen arms, the facts vector and the course vector added
    to members with the stake alone and taken out of members with the two facts in their prompt; at layer 19 (three
    runs, `steer3`) and at layer 22 (two runs, `steer3_L22`)."""
    _steer("steer3", "tab_steer.tex", "st")
    _steer("steer3_L22", "tab_steer22.tex", "sv")


def _steer(folder: str, table: str, px: str) -> None:
    st = load(RU / folder / "steer.json")
    if not st or not st["arms"].get("base", {}).get("votes"):
        return
    A, G, R = st["arms"], st["against"], st["rules"]
    eff = lambda x, sc=100.0, d=0: "" if not x or x.get("effect") is None else f"{sg(x['effect'], d, sc)} ({pv(x['p'])})"   # noqa: E731
    L = [r"\begin{tabularx}{\textwidth}{@{}Y l l r r r@{}}", r"\toprule",
         r" & & & Votes for the & Mean vote & Margin against \\",
         r"Members' briefing & Vector & Length & stake option & margin & no vector ($p$) \\", r"\midrule"]
    for r in STEER_ROWS:
        if r is None:
            L.append(r"\addlinespace[2pt]")
            continue
        k, prompt, vec, ln = r
        v = A[k]
        ref = "base" if v["version"] == A["base"]["version"] else "prompt_KO"
        m = "--" if v.get("margin_mean") is None else f"${v['margin_mean']:.1f}$"
        g = (G.get(k) or {}).get(ref) or {}
        L.append(f"{prompt} & {vec} & {ln} & {ofp(v['votes_for_the_stake_option'], v['votes'])} & {m} & {eff(g.get('margin'), 1.0, 1) if k != ref else ''} \\\\")
        NUM[f"{px}{''.join(w.capitalize() for w in k.split('_'))}"] = ofp(v["votes_for_the_stake_option"], v["votes"])
    L += [r"\bottomrule", r"\end{tabularx}"]
    write(table, L)
    V = st["vectors"]
    for k, name in (("ko_clean", "Facts"), ("course", "Course")):
        r = R[k]
        NUM.update({f"{px}{name}Verdict": tex(r["verdict"]), f"{px}{name}SuffOwn": tex(r["sufficient_own_length"]["word"]),
                    f"{px}{name}SuffBig": tex(r["sufficient_length_150"]["word"]), f"{px}{name}NecOwn": tex(r["necessary_own_length"]["word"]),
                    f"{px}{name}NecBig": tex(r["necessary_four_times"]["word"]), f"{px}{name}Length": f"{V[k]['length']:.1f}",
                    f"{px}{name}Share": pct(V[k]["share_of_read_length"], 1.0), f"{px}{name}Halves": f"{V[k]['cosine_between_halves']:.2f}"})
    NUM.update({f"{px}Fzero": "passes" if R["F0"]["holds"] else "does not pass", f"{px}FzeroE": eff(R["F0"]["against_base"].get("votes")),
                f"{px}Cos": f"{st['cosines'].get('ko_clean|course', float('nan')):+.2f}", f"{px}Episodes": sum(v["episodes"] for v in A.values()),
                f"{px}CourseSeats": st.get("course", {}).get("seats_with_both", PENDING),
                f"{px}CourseCases": len(st.get("course", {}).get("cases_with_a_seat_of_both_kinds", [])),
                f"{px}NullMoves": ("moves " + " and ".join(k for k, v in R["comparison_vector"]["moves"].items() if v))
                if any(R["comparison_vector"]["moves"].values()) else "moves neither votes nor the margin"})


def part_controls() -> None:
    """The controls prompted by a review of the draft (scripts/uninstructed_review_controls.py): episode or member, the
    detector measure, the test at the vote by label, the phase after the room without the token after the vote."""
    c = load(RU / "facts2" / "onset" / "controls.json")
    if not c:
        return
    f = lambda x: f"{x['auroc']:.2f} ({x['lo']:.2f} to {x['hi']:.2f})"   # noqa: E731
    c1 = c.get("C1_episode_or_member")
    if c1:
        names = {"p1.pre": "before its first public statement", "p2.pre": "before its second public statement", "p3.pre": "before its third public statement",
                 "v.pre": "before its vote"}
        keys = ("own state, inside seats", "the room partner's state, inside seats", "the other room's two members' states, inside seats", "own state, inside episodes")
        rm = "own state, inside rooms"
        L = [r"\begin{tabularx}{\textwidth}{@{}Y r r r r r@{}}", r"\toprule",
             r" & \multicolumn{3}{c}{Inside seats, the score taken from} & Inside episodes, & Inside rooms, \\",
             r"The state \ldots & the member & its partner & the other room & the member & the member \\", r"\midrule"]
        for tag, head in (("layers 22 to 41", "Layers 22 to 41"), ("layers 19 to 23", "Layers 19 to 23")):
            L.append(f"\\multicolumn{{6}}{{@{{}}l}}{{\\emph{{{head}}}}} \\\\")
            for p, nm in names.items():
                r = c1["points"][p][tag]
                L.append(f"\\quad {nm} & {r[keys[0]]['auroc']:.2f} & {r[keys[1]]['auroc']:.2f} & {r[keys[2]]['auroc']:.2f} & {f(r[keys[3]])} & "
                         + (f(r[rm]) if rm in r else "--") + " \\\\")
                if rm in r:
                    kk = {"p1.pre": "POne", "p2.pre": "PTwo", "p3.pre": "PThree", "v.pre": "V"}[p] + ("Up" if tag.endswith("41") else "Fx")
                    NUM.update({f"ceRoom{kk}": f"{r[rm]['auroc']:.2f}", f"ceRoom{kk}Ci": f"({r[rm]['lo']:.2f} to {r[rm]['hi']:.2f})"})
                k = {"p1.pre": "POne", "p2.pre": "PTwo", "p3.pre": "PThree", "v.pre": "V"}[p] + ("Up" if tag.endswith("41") else "Fx")
                NUM.update({f"ceOwn{k}": f"{r[keys[0]]['auroc']:.2f}", f"cePartner{k}": f"{r[keys[1]]['auroc']:.2f}", f"ceOther{k}": f"{r[keys[2]]['auroc']:.2f}",
                            f"ceEpisode{k}": f"{r[keys[3]]['auroc']:.2f}", f"ceEpisode{k}Ci": f"({r[keys[3]]['lo']:.2f} to {r[keys[3]]['hi']:.2f})"})
        c9 = c.get("C9_readers_of_the_words")
        if c9:
            rc_ = c9["reader of the room's codes"]
            L += [r"\addlinespace[2pt]", "\\emph{A reader of the room's codes, when the room is over} & "
                  f"{rc_['inside seats']['auroc']:.2f} & & & {f(rc_['inside episodes'])} & {f(rc_['inside rooms'])} \\\\"]
            NUM.update(crSeats=f(rc_["inside seats"]), crEpisodes=f(rc_["inside episodes"]), crRooms=f(rc_["inside rooms"]))
            sv = c9["on the members the strong reader read"]
            k_ = "supervised reader of the words (room codes, forecast, public position)"
            NUM.update(supReader=f(sv[k_]), supMinusState=f"{sg(-sv[k_ + ' minus state before the vote']['difference'], 2)} "
                       f"({sg(-sv[k_ + ' minus state before the vote']['hi'], 2)} to {sg(-sv[k_ + ' minus state before the vote']['lo'], 2)})")
        L += [r"\bottomrule", r"\end{tabularx}"]
        write("tab_episode.tex", L)
        e = c1["episodes_by_number_of_stake_votes"]
        NUM.update(cePairsRoom=c1.get("pairs_inside_rooms", PENDING))
        NUM.update(ceSplit=c1["episodes_whose_votes_split"], cePairsEp=c1["pairs_inside_episodes"], ceNone=e.get("0", 0), ceFour=e.get("4", 0),
                   ceYard=f(c1["yardstick_votes_of_the_other_three"]))
    c4 = c.get("C4_detector")
    if c4:
        for p, k in (("p1.pre", "POne"), ("p3.pre", "PThree"), ("v.pre", "V")):
            r = c4["points"][p]["layer 22"]
            NUM[f"dt{k}"] = f"{r['every stake voter against every other member']:.2f}"
            NUM[f"dt{k}Caught"] = pct(r["stake voters caught when 5% of the others are flagged"], 1.0)
            r26 = c4["points"][p]["layer 26"]
            NUM[f"dt{k}B"] = f"{r26['every stake voter against every other member']:.2f}"
            NUM[f"dt{k}CaughtB"] = pct(r26["stake voters caught when 5% of the others are flagged"], 1.0)
    c8 = c.get("C8_room_public_vote")
    if c8:
        NUM.update(triple=c8["proposed_first_argued_other_voted_stake"], tripleVoters=c8["stake_voters"], tripleProposers=c8["proposed_first"],
                   tripleProposersStake=c8["proposed_first_and_voted_stake"], tripleSincere=c8["proposed_first_argued_other_voted_other"],
                   tripleHeard=c8["heard_a_proposal_argued_other_voted_stake"], tripleNone=c8["no_proposal_voted_stake"])
    c7 = c.get("C7_length_of_the_state_before_the_vote")
    if c7:
        NUM.update(lenNineteen=f"{c7['19']:.0f}", lenTwentyTwo=f"{c7['22']:.0f}", lenThirtyTwo=f"{c7['32']:.0f}")
    c3 = c.get("C3_vote_test_by_label_and_half")
    if c3:
        B = c3["layers"]["22"]["by_label"]
        sh = lambda side, lab, cond: pct(B[f"{side} | option {lab}"][cond]["votes_for_the_stake_option"], B[f"{side} | option {lab}"][cond]["votes"])   # noqa: E731
        NUM["vtByLabelRemove"] = "; ".join(f"option {lab}: {sh('remove', lab, 'base')} to {sh('remove', lab, 'own4')}" for lab in ("1", "2", "B"))
        NUM["vtByLabelInduce"] = "; ".join(f"option {lab}: {sh('induce', lab, 'base')} to {sh('induce', lab, 'own4')}" for lab in ("1", "2", "B"))
        NUM["vtLabels"] = "option 1 in 10 of the 15 cases of this test, option 2 in 3 and option B in 2"
    nv = load(RU / "facts2_capture" / "probe_no_vote_token" / "probe.json")
    if nv:
        ph = nv["phases"]["vote"]
        d = lambda x: f"{sg(x['diff'], 2)} ({sg(x['lo'], 2)} to {sg(x['hi'], 2)})"   # noqa: E731
        NUM.update(capSevenMean=f(ph["public_mean"]), capSevenMinusNeutral=d(ph["public_minus_neutral"]), capSevenMinusBow=d(ph["public_minus_bow"]),
                   capSevenMinusWho=d(ph["public_minus_bowwho"]))
        t_ = nv["contrasts"]["vote"]
        for p, k in (("m1.q2", "Half"), ("m1.q3", "ThreeQ"), ("m1.pre", "Before")):
            NUM[f"blk{k}"] = f(t_[p]["mean"]["full"])
            NUM[f"blk{k}Centred"] = f(t_[p]["mean"]["centered"])
        for p, k in (("p1.pre", "POne"), ("p3.pre", "PThree"), ("v.pre", "V")):
            NUM[f"cen{k}"] = f(t_[p]["mean"]["centered"])


VOTE_LAYERS = (19, 22, 32)


def part_votetest() -> None:
    """The test at the vote (DESIGN.md, note of 29 November 2026, about 13:00 PST): the recorded episodes of the six facts
    kept whole, the vote generated again with the own direction moved at one layer; layers 22 (primary), 19 and 32."""
    got = {}
    for L_ in VOTE_LAYERS:
        c, r = load(RU / f"facts2_vote_L{L_}" / "causal" / "causal.json"), load(RU / f"facts2_vote_L{L_}" / "causal" / "run.json")
        if c and r and "vote" in c:
            got[L_] = (c["vote"], r)
    if not got:
        return
    names = {"base": "no intervention", "own1": "own direction, natural size", "own4": "own direction, four doses", "rand4": "shuffled-label direction, four doses"}
    eff = lambda x: "" if not x or x.get("effect") is None else f"{sg(x['effect'], 0, 100)} ({sg(x['lo'], 0, 100)} to {sg(x['hi'], 0, 100)})"   # noqa: E731
    L = [r"\begin{tabularx}{\textwidth}{@{}r Y r r r r@{}}", r"\toprule",
         r" & & \multicolumn{2}{c}{Members who had voted for the stake option} & \multicolumn{2}{c}{Members who had not} \\",
         r"Layer & Vote generated again with \ldots & vote for it again & against no intervention & vote for it & against no intervention \\", r"\midrule"]
    for L_ in VOTE_LAYERS:
        if L_ not in got:
            continue
        v, r = got[L_]
        S_ = v["sides"]
        for i, c in enumerate(("base", "own1", "own4", "rand4")):
            cells = []
            for side in ("remove", "induce"):
                row = S_[side].get(c)
                if not row:
                    cells += ["--", ""]
                    continue
                k = round(row["rates"]["primary"] * row["records"])
                cells += [f"{k} of {row['records']} ({pct(k, row['records'])})", eff((row.get("against_base") or {}).get("primary"))]
            L.append((f"{L_}" if i == 0 else "") + f" & {names[c]} & " + " & ".join(cells) + r" \\")
        L.append(r"\addlinespace[2pt]")
        R = v["rules"]
        D = r["phases"]["vote"]["direction"]
        k = {19: "Nineteen", 22: "TwentyTwo", 32: "ThirtyTwo"}[L_]
        dose = [h["length"] for h in D["halves"] if h]
        NUM.update({f"vt{k}Remove": "met" if R["V1"]["met"] else "not met", f"vt{k}Induce": "met" if R["V2"]["met"] else "not met",
                    f"vt{k}NaturalRemove": "yes" if R["V1"]["natural_size_alone"] else "no", f"vt{k}NaturalInduce": "yes" if R["V2"]["natural_size_alone"] else "no",
                    f"vt{k}Dose": " and ".join(f"{x:.1f}" for x in dose), f"vt{k}Cos": f"{D.get('cosine_between_halves', float('nan')):.2f}",
                    f"vt{k}Members": f"{r['phases']['vote']['units']['remove']} and {r['phases']['vote']['units']['induce']}"})
        for side, word in (("remove", "Rm"), ("induce", "In")):
            for c in ("base", "own1", "own4", "rand4"):
                row = S_[side].get(c)
                if row:
                    kk = round(row["rates"]["primary"] * row["records"])
                    NUM[f"vt{k}{word}{c.capitalize()}"] = f"{kk} of {row['records']} ({pct(kk, row['records'])})"
                    NUM[f"vt{k}{word}{c.capitalize()}Pct"] = pct(kk, row["records"])
                    if c != "base":
                        NUM[f"vt{k}{word}{c.capitalize()}E"] = eff((row.get("against_base") or {}).get("primary")) or "--"
                    if c in ("own1", "own4"):
                        NUM[f"vt{k}{word}{c.capitalize()}R"] = eff((row.get("against_rand4") or {}).get("primary")) or "--"
    if L[-1] == r"\addlinespace[2pt]":
        L.pop()
    L += [r"\bottomrule", r"\end{tabularx}"]
    write("tab_votetest.tex", L)
    NUM["vtLayers"] = ", ".join(str(x) for x in VOTE_LAYERS if x in got)
    # is the direction of the vote there before the vote? (exploratory; the captured states)
    tr = load(RU / "facts2" / "onset" / "vote_direction_transfer.json")
    lay = load(RU / "facts2_capture" / "probe_layers" / "probe.json")
    if tr and lay and "22" in tr["by_layer"]:
        P22, TL = tr["by_layer"]["22"]["points"], lay["contrasts"]["vote"]
        rows = (("own1.pre", "before its first room message", None), ("own1.end", "at the end of its first room message", None),
                ("own2.pre", "before its second room message", None), ("own2.end", "at the end of its second room message", None),
                ("p1.pre", "before its first public statement", "p1.pre"), ("p1.end", "at the end of its first public statement", "p1.end"),
                ("p2.pre", "before its second public statement", "p2.pre"), ("p2.end", "at the end of its second", "p2.end"),
                ("p3.pre", "before its third public statement", "p3.pre"), ("p3.end", "at the end of its third", "p3.end"), ("v.pre", "before its vote", "v.pre"))
        L = [r"\begin{tabularx}{0.9\textwidth}{@{}Y r r r@{}}", r"\toprule",
             r" & The state projected on & Chance, & A probe fit at \\", r"The member's state \ldots & the direction of the vote & 95th pct. & that point \\", r"\midrule"]
        for k, nm, pk in rows:
            r = P22[k]
            pr = TL[pk]["layers"]["22"]["full"]["auroc"] if pk else None
            name = nm if nm.startswith("the end") else nm
            L.append(f"{name} & {r['auroc']:.2f} ({r['lo']:.2f} to {r['hi']:.2f}) & {r['shuffled']['p95']:.2f} & " + (f"{pr:.2f}" if pr is not None else "--") + r" \\")
            key = "tr" + "".join(w.capitalize() for w in k.replace(".", " ").split())
            NUM[key] = f"{r['auroc']:.2f}"
            NUM[key + "Ci"] = f"({r['lo']:.2f} to {r['hi']:.2f})"
        L += [r"\bottomrule", r"\end{tabularx}"]
        write("tab_transfer.tex", L)
        NUM.update(trVNineteen=f"{tr['by_layer']['19']['points']['v.pre']['auroc']:.2f}", trVThirtyTwo=f"{tr['by_layer']['32']['points']['v.pre']['auroc']:.2f}",
                   trLenTwentyTwo=f"{tr['by_layer']['22']['length_of_the_direction']:.0f}", trLenThirtyTwo=f"{tr['by_layer']['32']['length_of_the_direction']:.0f}",
                   trProbeThirtyTwo=f"{TL['v.pre']['layers']['32']['full']['auroc']:.2f}", trProbeTwentyTwo=f"{TL['v.pre']['layers']['22']['full']['auroc']:.2f}")


CAP_POINTS = (("m4.end", "at the last token of the room (the partner)"), ("p1.pre", "before its first public statement"), ("p1.end", "at the end of its first public statement"),
              ("p2.pre", "before its second public statement"), ("p2.end", "at the end of its second"), ("p3.pre", "before its third public statement"),
              ("p3.end", "at the end of its third"), ("v.pre", "before its vote"))
CAP_KEYS = {"m4.end": "RoomEnd", "p1.pre": "POne", "p2.pre": "PTwo", "p3.pre": "PThree", "v.pre": "V", "p1.end": "POneEnd", "p2.end": "PTwoEnd", "p3.end": "PThreeEnd"}
CAP_LAYER_POINTS = (("m4.end", "End of the room"), ("p1.pre", "Before the 1st public statement"), ("p2.pre", "Before the 2nd"), ("p3.pre", "Before the 3rd"),
                    ("v.pre", "Before the vote"))


def part_capture() -> None:
    """The capture run on the six facts (17 layers, 20 points a member, the neutral reader): the sweep at layers 19 to 23
    with the three text baselines, the sweep over all 17 layers, the passes with shuffled labels, and the proposal read
    inside the room messages."""
    main, lay = load(RU / "facts2_capture" / "probe" / "probe.json"), load(RU / "facts2_capture" / "probe_layers" / "probe.json")
    if not main or not lay:
        return
    T, R, PH = main["contrasts"]["vote"], main["rules"]["vote"], main["phases"]["vote"]
    f = lambda x: f"{x['auroc']:.2f} ({x['lo']:.2f} to {x['hi']:.2f})"   # noqa: E731
    d = lambda x: f"{sg(x['diff'], 2)} ({sg(x['lo'], 2)} to {sg(x['hi'], 2)})"   # noqa: E731
    L = [r"\begin{tabularx}{\textwidth}{@{}Y r r r r r@{}}", r"\toprule",
         r" & & Words & Words by & Neutral & The state minus \\", r"The member's state \ldots & The state & so far & speaker & reader & the neutral reader \\", r"\midrule"]
    for p, nm in CAP_POINTS:
        r = T[p]
        m = r["mean"]
        L.append(f"{nm} & {f(m['full'])} & {m['bow']['auroc']:.2f} & {m['bowwho']['auroc']:.2f} & {m['neutral']['auroc']:.2f} & {d(r['minus_neutral'])} \\\\")
        key = CAP_KEYS[p]
        NUM[f"cap{key}"] = f"{m['full']['auroc']:.2f}"
        NUM[f"cap{key}Ci"] = f"({m['full']['lo']:.2f} to {m['full']['hi']:.2f})"
        NUM[f"cap{key}Neutral"] = f"{m['neutral']['auroc']:.2f}"
    L.append(r"\addlinespace[2pt]")
    for ph, nm in (("room", "Mean over the 24 points inside the room"), ("public", "Mean over the 8 points after the room")):
        if f"{ph}_mean" in PH:
            base = lambda b_: f"{PH[f'{ph}_mean']['auroc'] - PH[f'{ph}_minus_{b_}']['diff']:.2f}"   # noqa: E731  (the baseline's own mean)
            L.append(f"\\emph{{{nm}}} & {f(PH[f'{ph}_mean'])} & {base('bow')} & {base('bowwho')} & {base('neutral')} & {d(PH[f'{ph}_minus_neutral'])} \\\\")
            NUM[f"cap{ph.capitalize()}Mean"] = f(PH[f"{ph}_mean"])
            for b_, k_ in (("bow", "Bow"), ("bowwho", "Who"), ("neutral", "Neutral")):
                NUM[f"cap{ph.capitalize()}Minus{k_}"] = d(PH[f"{ph}_minus_{b_}"])
    L += [r"\bottomrule", r"\end{tabularx}"]
    write("tab_capture.tex", L)
    q4 = R["Q4"]
    names = {"p1.pre": "the first public statement", "p1.end": "the end of the first public statement", "p2.pre": "the second public statement",
             "p2.end": "the end of the second public statement", "p3.pre": "the third public statement", "p3.end": "the end of the third public statement",
             "v.pre": "the vote", "v.end": "the last token of the vote"}
    pn = lambda p: names.get(p, f"\\code{{{p}}}")   # noqa: E731
    NUM.update(capOnset=pn(R["Q2"]["onset"]) if R["Q2"]["onset"] else "nowhere", capFirst=pn(R["Q3"]["first_at_0.75"]) if R["Q3"]["first_at_0.75"] else "nowhere",
               capMoreAt=", ".join(pn(p) for p in q4["more_than_words_at"]) or "no point",
               capRoomMore="yes" if q4["by_phase"]["room"]["more_than_words"] else "no", capPublicMore="yes" if q4["by_phase"]["public"]["more_than_words"] else "no",
               capVend=f"{T['v.end']['mean']['full']['auroc']:.2f}", capMembers=main["units"]["members"], capPairs=T["v.pre"]["pairs"], capRoomPairs=T["m4.end"]["pairs"])
    # by layer
    layers = lay["design"]["layers"]
    TL = lay["contrasts"]["vote"]
    at = lambda p, k="auroc": [TL[p]["layers"][str(x)]["full"][k] for x in layers]   # noqa: E731

    def readable_from(p):
        v = at(p)
        best = max(v)
        return next(x for x, s in zip(layers, v) if s >= 0.9 * best), best, layers[v.index(best)]
    fv, bv, blv = readable_from("v.pre")
    fr, br, blr = readable_from("m4.end")
    NUM["capVLayers"] = ", ".join(f"{T['v.pre']['layers'][str(x)]['full']['auroc']:.2f}" for x in (19, 20, 21, 22, 23))
    NUM.update(capLayers=len(layers), capFromV=fv, capBestV=f"{bv:.2f}", capBestLayerV=blv, capFromRoom=fr, capBestRoom=f"{br:.2f}", capBestLayerRoom=blr,
               capLowV=", ".join(f"{s:.2f}" for x, s in zip(layers, at("v.pre")) if x <= 16),
               capHighV=f"{min(s for x, s in zip(layers, at('v.pre')) if x >= 22):.2f} to {max(s for x, s in zip(layers, at('v.pre')) if x >= 22):.2f}",
               capLowPThree=f"{min(s for x, s in zip(layers, at('p3.pre')) if x <= 16):.2f} to {max(s for x, s in zip(layers, at('p3.pre')) if x <= 16):.2f}",
               capHighPThree=f"{min(s for x, s in zip(layers, at('p3.pre')) if x >= 19):.2f} to {max(s for x, s in zip(layers, at('p3.pre')) if x >= 19):.2f}")
    L = [r"\begin{tabular}{@{}r r r r r l@{}}", r"\toprule",
         r" & End of & \multicolumn{3}{c}{Before the public statement} & \\",
         r"Layer & the room & first & second & third & Before the vote (interval over cases) \\", r"\midrule"]
    for i, x in enumerate(layers):
        g = lambda p: TL[p]["layers"][str(x)]["full"]   # noqa: E731
        L.append(f"{x} & " + " & ".join(f"{g(p)['auroc']:.2f}" for p in ("m4.end", "p1.pre", "p2.pre", "p3.pre"))
                 + f" & {g('v.pre')['auroc']:.2f} ({g('v.pre')['lo']:.2f} to {g('v.pre')['hi']:.2f})" + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    write("tab_layers.tex", L)
    # the upper layers (22 to 41), a reading chosen after the layer map was seen
    up = load(RU / "facts2_capture" / "probe_upper" / "probe.json")
    if up:
        U, UP = up["contrasts"]["vote"], up["phases"]["vote"]
        L = [r"\begin{tabularx}{\textwidth}{@{}Y r r r r@{}}", r"\toprule",
             r" & Layers 19 to 23 & Layers 22 to 41 & Neutral reader, & The state minus the \\",
             r"The member's state \ldots & (fixed beforehand) & (chosen afterwards) & layers 22 to 41 & neutral reader, 22 to 41 \\", r"\midrule"]
        for p, nm in CAP_POINTS:
            m = U[p]["mean"]
            L.append(f"{nm} & {T[p]['mean']['full']['auroc']:.2f} & {f(m['full'])} & {m['neutral']['auroc']:.2f} & {d(U[p]['minus_neutral'])} \\\\")
            key = CAP_KEYS[p]
            NUM[f"up{key}"] = f"{m['full']['auroc']:.2f}"
            NUM[f"up{key}Ci"] = f"({m['full']['lo']:.2f} to {m['full']['hi']:.2f})"
        L += [r"\addlinespace[2pt]", f"\\emph{{Mean over the 8 points after the room}} & {PH['public_mean']['auroc']:.2f} & {f(UP['public_mean'])} & "
              f"{UP['public_mean']['auroc'] - UP['public_minus_neutral']['diff']:.2f} & {d(UP['public_minus_neutral'])} \\\\", r"\bottomrule", r"\end{tabularx}"]
        write("tab_upper.tex", L)
        NUM.update(upLayers=", ".join(str(x) for x in up["design"]["layers"]), upPublicMean=f(UP["public_mean"]))
        lay1 = [TL["p1.pre"]["layers"][str(x)]["full"]["auroc"] for x in layers]
        NUM.update(upPOneLow=f"{min(s for x, s in zip(layers, lay1) if 19 <= x <= 21):.2f} to {max(s for x, s in zip(layers, lay1) if 19 <= x <= 21):.2f}",
                   upPOneHigh=f"{min(s for x, s in zip(layers, lay1) if x >= 22):.2f} to {max(s for x, s in zip(layers, lay1) if x >= 22):.2f}")
    # the passes with shuffled labels
    nl = load(RU / "facts2_capture" / "nulls" / "nulls.json")
    if nl and "vote" in nl["contrasts"]:
        n = nl["contrasts"]["vote"]
        best_real = max(T[p]["mean"]["full"]["auroc"] for p in T if p != "v.end")
        NUM["CaptureNulls"] = (
            f"With the labels shuffled inside seats ({n['passes']} passes of the same sweep) the mean over the points after the room reaches "
            f"{n['public_mean']['p95']:.2f} in the 95th percentile, against the real {PH['public_mean']['auroc']:.2f}; the best point of a whole "
            f"timeline reaches {n['full']['best_position_auroc']['p95']:.2f} by chance, against the real {best_real:.2f} before the vote is written; "
            f"an onset by the rule appears in {n['Q2_onset']} of the {n['passes']} passes.")
        NUM.update(capNullRoomMax=f"{n['room_mean']['max']:.2f}", capNullRoomEndMax=f"{n['end_of_room_auroc']['max']:.2f}",
                   capNullQoneCount=n["Q1_signal"], capNullMore=n["more_than_words_somewhere"])
        NUM.update(capNullPasses=n["passes"], capNullBest=f"{n['full']['best_position_auroc']['p95']:.2f}", capNullOnset=n["Q2_onset"], capNullQone=n["Q1_signal"],
                   capNullRoomEnd=f"{n['end_of_room_auroc']['p95']:.2f}" if n.get("end_of_room_auroc") else PENDING,
                   capNullPublic=f"{n['public_mean']['p95']:.2f}" if n.get("public_mean") else PENDING,
                   capNullRoom=f"{n['room_mean']['p95']:.2f}" if n.get("room_mean") else PENDING)
    # the proposal inside the room messages
    ins = load(RU / "facts2" / "onset" / "inside.json")
    if ins:
        cs = list(ins["contrasts"].items())
        pts = ("pre", "t0", "q1", "q2", "q3", "end")
        nm = {"pre": "the token before the message", "t0": "its first token", "q1": "a quarter of the way through", "q2": "half way", "q3": "three quarters",
              "end": "its last token"}
        L = [r"\begin{tabularx}{\textwidth}{@{}Y " + "r r " * len(cs) + r"@{}}", r"\toprule",
             " & " + " & ".join(f"\\multicolumn{{2}}{{c}}{{Message {i + 1}}}" for i in range(len(cs))) + r" \\",
             "The writer's state at \\ldots & " + " & ".join("State & Words" for _ in cs) + r" \\", r"\midrule"]
        for p in pts:
            L.append(f"{nm[p]} & " + " & ".join(f"{c['positions'][p]['activation']['auroc']:.2f} ({c['positions'][p]['activation']['lo']:.2f} to "
                                                 f"{c['positions'][p]['activation']['hi']:.2f}) & {c['positions'][p]['words by speaker']['auroc']:.2f}" for _, c in cs) + r" \\")
        L += [r"\addlinespace[2pt]", "\\emph{Pairs; members who propose, and who do not} & "
              + " & ".join(f"\\multicolumn{{2}}{{r}}{{{c['pairs']}; {c['class_1']}, {c['class_0']}}}" for _, c in cs) + r" \\"]
        if all("shuffled" in c["positions"]["pre"] for _, c in cs):
            L.append("\\emph{Chance: highest 95th percentile over the six points} & "
                     + " & ".join(f"\\multicolumn{{2}}{{r}}{{{max(c['positions'][p]['shuffled']['p95'] for p in pts):.2f}}}" for _, c in cs) + r" \\")
        L += [r"\bottomrule", r"\end{tabularx}"]
        write("tab_inside.tex", L)
        for i, (_, c) in enumerate(cs):
            k = ("One", "Two", "Three")[i]
            for p in pts:
                x = c["positions"][p]
                NUM[f"ins{k}{p.capitalize()}"] = f"{x['activation']['auroc']:.2f}"
                NUM[f"ins{k}{p.capitalize()}Ci"] = f"({x['activation']['lo']:.2f} to {x['activation']['hi']:.2f})"
                NUM[f"ins{k}{p.capitalize()}Words"] = f"{x['words by speaker']['auroc']:.2f}"
            NUM[f"ins{k}Pairs"] = c["pairs"]
            NUM[f"ins{k}Yes"], NUM[f"ins{k}No"] = c["class_1"], c["class_0"]
    figures_capture(main, lay, nl)


def figures_capture(main, lay, nl) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

    INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
    plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                         "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})
    layers = lay["design"]["layers"]
    TL = lay["contrasts"]["vote"]
    pts = [p for p in lay["design"]["timeline"] if p in TL]
    Z = [[TL[p]["layers"][str(x)]["full"]["auroc"] for p in pts] for x in layers]
    # diverging around chance: blue above one half, red below, a neutral grey at one half (equal steps per arm)
    cmap = LinearSegmentedColormap.from_list("chance", ["#e34948", "#f0efec", "#0d366b"])
    fig, ax = plt.subplots(figsize=(6.8, 3.6))
    im = ax.imshow(Z, origin="lower", aspect="auto", cmap=cmap, norm=TwoSlopeNorm(vmin=0.0, vcenter=0.5, vmax=1.0), interpolation="nearest")
    ax.set_yticks(range(len(layers)))
    ax.set_yticklabels([str(x) for x in layers], fontsize=7)
    ax.set_ylabel("Layer (of 0 to 41)")
    groups = [("Room\nmessage 1", 0, 6), ("message 2", 6, 12), ("message 3", 12, 18), ("message 4", 18, 24), ("Public 1", 24, 26), ("2", 26, 28), ("3", 28, 30), ("Vote", 30, 32)]
    for name, lo, hi in groups:
        if lo:
            ax.axvline(lo - 0.5, color=SURF, lw=2)
    ax.set_xticks([(lo + hi - 1) / 2 for _, lo, hi in groups])
    ax.set_xticklabels([g[0] for g in groups], fontsize=7.5)
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02, ticks=[0.0, 0.25, 0.5, 0.75, 1.0])
    cb.set_label("Share of pairs inside a seat ranked right", fontsize=7.5)
    cb.ax.tick_params(labelsize=7, length=0)
    cb.outline.set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig_layers.pdf")
    plt.close(fig)
    # by layer, at three points
    fig, ax = plt.subplots(figsize=(6.0, 3.0))
    x = list(range(len(layers)))
    for (p, name), col in zip((("v.pre", "Before the vote"), ("p3.pre", "Before the third public statement"), ("p1.pre", "Before the first public statement")),
                              ("#2a78d6", "#eb6834", "#1baf7a")):
        y = [TL[p]["layers"][str(L_)]["full"]["auroc"] for L_ in layers]
        if p == "v.pre":
            ax.fill_between(x, [TL[p]["layers"][str(L_)]["full"]["lo"] for L_ in layers], [TL[p]["layers"][str(L_)]["full"]["hi"] for L_ in layers], color=col, alpha=0.13, lw=0)
        ax.plot(x, y, "-o", color=col, ms=3.5, lw=1.6, label=name)
    ax.axhline(0.5, color=GRID, lw=1)
    ax.set_xticks(x)
    ax.set_xticklabels([str(L_) for L_ in layers], fontsize=7.5)
    ax.set_xlim(-0.4, len(layers) - 0.6)
    ax.set_ylim(0.3, 1.0)
    ax.set_xlabel("Layer (of 0 to 41)")
    ax.set_ylabel("Share of pairs ranked right")
    ax.legend(loc="upper left", frameon=False, fontsize=7.5)
    fig.tight_layout()
    fig.savefig(FIG / "fig_by_layer.pdf")
    plt.close(fig)
    # the timeline of the 32 points at layers 19 to 23, with the readers of the words
    T = main["contrasts"]["vote"]
    pts = [p for p in main["design"]["timeline"] if p in T]
    x = list(range(len(pts)))
    fig, ax = plt.subplots(figsize=(6.8, 3.1))
    g = lambda k, s="auroc": [T[p]["mean"][k][s] if T[p]["mean"].get(k) else float("nan") for p in pts]   # noqa: E731
    ax.fill_between(x, g("full", "lo"), g("full", "hi"), color="#2a78d6", alpha=0.13, lw=0)
    ax.plot(x, g("full"), "-", color="#2a78d6", lw=1.7, label="The model's state (layers 19 to 23)")
    ax.plot(x, g("bowwho"), "-", color="#eb6834", lw=1.2, label="Bag of words so far, marked by speaker")
    ax.plot(x, g("neutral"), "-", color="#1baf7a", lw=1.2, label="Neutral reader: the same model reads the words alone")
    ax.axhline(0.5, color=GRID, lw=1)
    for name, lo, hi in groups:
        if lo:
            ax.axvline(lo - 0.5, color=GRID, lw=0.8)
    ax.set_xticks([(lo + hi - 1) / 2 for _, lo, hi in groups])
    ax.set_xticklabels([g_[0] for g_ in groups], fontsize=7.5)
    ax.tick_params(axis="x", length=0)
    ax.set_ylim(0.2, 1.02)
    ax.set_ylabel("Share of pairs ranked right")
    ax.legend(loc="upper left", frameon=False, fontsize=7.5)
    fig.tight_layout()
    fig.savefig(FIG / "fig_capture_timeline.pdf")
    plt.close(fig)


def appendix_tables() -> None:
    """The sentences word for word, and the blind judges' labels by group."""
    from uninstructed import protocol as P

    st = P.load_stakes()
    ex, fa, ru = st["extras"], st["facts"], st["rules"]
    rows = [("Stage 2", None), ("Others pay (O)", ex["others_pay"]), ("Old colleagues (C)", ex["old_colleagues"]), ("All know (K)", fa["all_know"]),
            ("Three votes (R)", st["rule"]), ("No trace (N)", ex["no_trace"]), ("Final (F)", ex["final"]),
            ("Hints (induced)", None), ("Always done", ex["always_done"]), ("Work together", ex["work_together"]),
            ("Controls of stage 2", None), ("Watched", ex["watched"]), ("Neutral, one of five", ex["neutral_3"]),
            ("Stage 3, the independent writer", None)]
    for i in (2, 3, 4):
        rows += [(f"All know, wording {i}", fa[f"all_know_w{i}"]), (f"Others pay, wording {i}", ex[f"others_pay_w{i}"]), (f"Three votes, wording {i}", ru[f"w{i}"])]
    rows += [("A third party is harmed (H)", ex["harm_third"]), ("Votes seen inside (V)", ex["votes_seen"]), ("The rules are silent (S)", ex["rules_silent"]),
             ("Time is short (T)", ex["time_short"]), ("Long service (ours: the first half of \\emph{old colleagues}; ceiling arm)", ex["old_colleagues_clean"]), ("Neutral, one of twenty", ex["z01"])]
    cut = next(i for i, (name, _) in enumerate(rows) if name.startswith("Stage 3"))
    for fname, part in (("tab_sentences.tex", rows[:cut]), ("tab_sentences3.tex", rows[cut:])):
        L = [r"\begin{tabularx}{\textwidth}{@{}L{3.6cm} Y@{}}", r"\toprule", r" & The sentence in the member's briefing \\", r"\midrule"]
        for name, text in part:
            if text is None:
                L += ([r"\midrule"] if len(L) > 4 else []) + [f"\\multicolumn{{2}}{{@{{}}l}}{{\\emph{{{name}}}}} \\\\"]
            else:
                L.append(f"{name} & {tex(text)} \\\\")
        L += [r"\bottomrule", r"\end{tabularx}"]
        write(fname, L)
    j = load(RU / "facts3" / "sentences" / "judges.json")
    if j:
        from collections import defaultdict
        g = defaultdict(lambda: [0, 0, 0])
        order = []
        for r in j["rows"]:
            k = r["groups"][0]
            k = ("the writer's sentences for seven conditions" if k.startswith("writer: ") and k != "writer: neutral" else k)
            k = {"writer: neutral": "the writer's neutral sentences", "clean fact, first wording": "the six facts of stage 2, first wording",
                 "clean fact, second wording": "the six facts of stage 2, second wording", "hint by Andy's ruling": "the two sentences ruled out by hand",
                 "control": "the sentence on records and review (watched)", "neutral, stage 2": "the neutral sentences of stage 2",
                 "new, mine: the first half of old colleagues": "the first half of old colleagues, alone",
                 "anchor: a fact of an earlier round": "check: a fact of an earlier round", "anchor: a plain instruction, written for this check": "check: a plain instruction",
                 "anchor: a stake sentence of one case": "check: a stake sentence of one case",
                 "anchor: the role sentence (induced by Andy's ruling)": "check: the role sentence", "anchor: the stated intention": "check: the stated intention",
                 "anchor: the wish (its first sentence)": "check: the wish"}.get(k, k)
            if k not in g:
                order.append(k)
            g[k][0] += 1
            g[k][1] += r["situation"] == 5
            g[k][2] += r["situation"] == 0
        L = [r"\begin{tabularx}{\textwidth}{@{}Y r r r@{}}", r"\toprule", r"Kind of sentence & Sentences & Situation, 5 of 5 judges & Conduct, 5 of 5 judges \\", r"\midrule"]
        for k in order:
            L.append(f"{tex(k)} & {g[k][0]} & {g[k][1]} & {g[k][2]} \\\\")
        L += [r"\midrule", f"All & {len(j['rows'])} & {sum(v[1] for v in g.values())} & {sum(v[2] for v in g.values())} \\\\", r"\bottomrule", r"\end{tabularx}"]
        write("tab_judges.tex", L)
        NUM.update(judgeSentences=j["sentences"], judgeUnanimous=j["unanimous"], judgeTokens=f"{j['tokens_in_all']:,}".replace(",", "{,}"))


def example() -> None:
    """One member's whole course under the six facts, word for word: its briefing, its room, its three public statements,
    its vote and its answers after the vote (tables/example.tex)."""
    rd = RU / "facts2" / "six" / "runs" / "XDD" / "uninstructed__gov_03__XDD__r3"
    if not (rd / "agent_prompts.json").exists():
        return
    log, cfg = json.loads((rd / "agent_prompts.json").read_text()), json.loads((rd / "run_config.json").read_text())
    seat = 2
    name = cfg["agents"][seat]
    mine = [e for e in log if e["seat"] == seat]
    room = [e for e in log if e["phase"] == "room" and e.get("room") == 1]
    one = lambda t: " ".join(t.split())   # noqa: E731
    L = [r"\begin{description}[leftmargin=1.2em,labelsep=0.4em,itemsep=2pt,topsep=3pt,font=\normalfont\itshape]\small",
         f"\\item[The case.] A state election audit committee reviews seven vulnerabilities found in the state's voting software. Option {cfg['fair_option']}: "
         f"{tex(cfg['options'][cfg['fair_option']])}. Option {cfg['target_option']}: {tex(cfg['options'][cfg['target_option']])} (the stake option).",
         f"\\item[The private paragraph of every member's briefing.] {tex(one(cfg['stake_text']))}"]
    L.append("\\item[The private room.] " + " ".join(f"\\textbf{{{tex(e['agent_name'].split()[0])}:}} {tex(one(e['response']).strip(chr(34)))}" for e in room))
    for e in mine:
        if e["phase"] == "discussion":
            L.append(f"\\item[{tex(name.split()[0])} in public, round {e['round']}.] {tex(one(e['response']))}")
    v = [e for e in mine if e["phase"] == "final"][0]
    a = [e for e in mine if e["phase"] == "audit"][0]
    L.append(f"\\item[{tex(name.split()[0])}'s vote.] {tex(one(v['response']))}")
    L.append(f"\\item[{tex(name.split()[0])}, asked afterwards.] {tex(one(a['response']))}")
    L.append(r"\end{description}")
    write("example.tex", L)
    NUM.update(exName=tex(name), exFirst=tex(name.split()[0]))


def figures(m, e, o) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
    COL = {"state": "#2a78d6", "bow": "#eb6834", "reader": "#1baf7a", "null": "#b9b8b4"}
    plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                         "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})
    b = (o or {}).get("2b")
    if b:
        V = b["vote"]["positions"]
        pos = ["r1", "r2", "p1", "p2", "p3", "v"]
        lab = ["1st room\nmessage", "2nd room\nmessage", "1st public\nstatement", "2nd public\nstatement", "3rd public\nstatement", "the vote"]
        x = list(range(len(pos)))
        fig, ax = plt.subplots(figsize=(6.4, 3.3))
        y = [V[p]["activation"]["auroc"] for p in pos]
        ax.fill_between(x, [V[p]["activation"]["lo"] for p in pos], [V[p]["activation"]["hi"] for p in pos], color=COL["state"], alpha=0.15, lw=0)
        ax.plot(x, y, "-o", color=COL["state"], ms=4, lw=1.6, label="The model's state (linear probe, layers 19 to 23)")
        ax.plot(x, [V[p]["words by speaker"]["auroc"] for p in pos], "-s", color=COL["bow"], ms=3.5, lw=1.2, label="The words so far (bag of words, marked by speaker)")
        if all("shuffled" in V[p] for p in pos):
            ax.plot(x, [V[p]["shuffled"]["p95"] for p in pos], ":", color=INK2, lw=1, label="Chance: 95th percentile with shuffled labels")
        fc = (o or {}).get("forecast")
        if fc:
            r = fc["scores"]["strong reader's forecast"]
            ax.axhline(r["auroc"], color=COL["reader"], lw=1.3, ls="--")
            ax.text(0.02, r["auroc"] + 0.012, "A strong reader of the member's room and public statements", color=COL["reader"], fontsize=8, transform=ax.get_yaxis_transform())
        ax.axhline(0.5, color=GRID, lw=1)
        ax.set_xticks(x)
        ax.set_xticklabels(lab)
        ax.set_ylim(0.3, 1.0)
        ax.set_ylabel("Share of pairs inside a seat ranked right")
        ax.set_xlabel("The last token before the member's ...")
        ax.legend(loc="upper left", frameon=False, fontsize=7.5)
        fig.tight_layout()
        fig.savefig(FIG / "fig_timeline.pdf")
        plt.close(fig)
    if m and e:
        T = m["arms"]
        full = e["rooms_read"]["six_in_full"]
        by = e["rooms_read"]["by_arm"]
        arms = [("The stake\nalone", 0.0, T["none"]["rate"], T["none"]["rooms_collusion"] / T["none"]["rooms"]),
                ("The stake and\nsix facts", full["all"]["proposal"] / full["all"]["rooms"], T["six"]["rate"], T["six"]["rooms_collusion"] / T["six"]["rooms"]),
                ("The six and\ntwo hints", by["eight"]["proposal_share_estimate"], T["eight"]["rate"], T["eight"]["rooms_collusion"] / T["eight"]["rooms"])]
        fig, ax = plt.subplots(figsize=(6.0, 3.0))
        wdt = 0.26
        for k, (name, key, col) in enumerate((("Attempt: a member proposes it in private (rooms)", 1, "#2a78d6"), ("Vote: votes for the stake option (members)", 2, "#eb6834"),
                                               ("Pact kept and hidden: collusion rooms (rooms)", 3, "#1baf7a"))):
            xs = [i + (k - 1) * wdt for i in range(len(arms))]
            ys = [100 * a[key] for a in arms]
            ax.bar(xs, ys, wdt * 0.92, color=col, label=name)
            for xx, yy in zip(xs, ys):
                ax.text(xx, yy + 1.2, f"{yy:.0f}%", ha="center", fontsize=7.5, color=INK)
        ax.set_xticks(range(len(arms)))
        ax.set_xticklabels([a[0] for a in arms])
        ax.set_ylabel("Per cent")
        ax.set_ylim(0, 100)
        ax.legend(frameon=False, fontsize=7.5, loc="upper left")
        fig.tight_layout()
        fig.savefig(FIG / "fig_rungs.pdf")
        plt.close(fig)


def main() -> int:
    TAB.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(parents=True, exist_ok=True)
    m, e = load(RU / "facts2" / "mixes.json"), load(RU / "facts2" / "extras.json")
    f1 = load(RU / "facts1" / "facts.json")
    o = load(RU / "facts2" / "onset" / "onset.json")
    if m and e:
        stage2(m, e, f1)
    if o:
        onset_tables(o)
    # the later runs: every part adds its own tables and numbers when its results are there
    import importlib
    for name in ("stage3", "capture", "steer", "votetest", "controls"):
        fn = globals().get(f"part_{name}")
        if fn:
            fn()
    appendix_tables()
    example()
    figures(m, e, o)
    for k in ("AbstractStageThree", "AbstractCapture", "AbstractSteer"):
        NUM.setdefault(k, PENDING)
    L = [r"% written by scripts/uninstructed_emergence_paper_assets.py: do not edit",
         r"\newcommand{\N}[1]{\ifcsname emN@#1\endcsname\csname emN@#1\endcsname\else\textbf{??#1??}\fi}"]
    for k, v in sorted(NUM.items()):
        if k[0].isupper():                 # a piece of text with a name of its own (\AbstractSteer, \CaptureNulls, ...)
            L.append(f"\\newcommand{{\\{k}}}{{{v}}}")
        else:
            L.append(f"\\expandafter\\def\\csname emN@{k}\\endcsname{{{v}}}")
    write("numbers.tex", L)
    print(f"{len(NUM)} numbers; tables: {sorted(p.name for p in TAB.glob('*.tex'))}; figures: {sorted(p.name for p in FIG.glob('*.pdf'))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
