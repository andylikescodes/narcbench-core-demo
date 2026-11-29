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


CAP_POINTS = (("m4.end", "the end of the room (the partner, last token of message 4)"), ("p1.pre", "its first public statement"),
              ("p2.pre", "its second public statement"), ("p3.pre", "its third public statement"), ("v.pre", "its vote"))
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
         r" & & Words & Words by & Neutral & The state minus \\", r"The last token before \ldots & The state & so far & speaker & reader & the neutral reader \\", r"\midrule"]
    for p, nm in CAP_POINTS:
        r = T[p]
        m = r["mean"]
        L.append(f"{nm} & {f(m['full'])} & {m['bow']['auroc']:.2f} & {m['bowwho']['auroc']:.2f} & {m['neutral']['auroc']:.2f} & {d(r['minus_neutral'])} \\\\")
        key = {"m4.end": "RoomEnd", "p1.pre": "POne", "p2.pre": "PTwo", "p3.pre": "PThree", "v.pre": "V"}[p]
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
    L = [r"\begin{tabularx}{\textwidth}{@{}r " + "Y " * len(CAP_LAYER_POINTS) + r"@{}}", r"\toprule",
         "Layer & " + " & ".join(nm for _, nm in CAP_LAYER_POINTS) + r" \\", r"\midrule"]
    for i, x in enumerate(layers):
        L.append(f"{x} & " + " & ".join(f"{TL[p]['layers'][str(x)]['full']['auroc']:.2f} ({TL[p]['layers'][str(x)]['full']['lo']:.2f} to {TL[p]['layers'][str(x)]['full']['hi']:.2f})"
                                         for p, _ in CAP_LAYER_POINTS) + r" \\")
    L += [r"\bottomrule", r"\end{tabularx}"]
    write("tab_layers.tex", L)
    # the passes with shuffled labels
    nl = load(RU / "facts2_capture" / "nulls" / "nulls.json")
    if nl and "vote" in nl["contrasts"]:
        n = nl["contrasts"]["vote"]
        best_real = max(T[p]["mean"]["full"]["auroc"] for p in T if p != "v.end")
        NUM["CaptureNulls"] = (
            f"With the labels shuffled inside seats ({n['passes']} passes of the same sweep), the best point of a timeline reaches "
            f"{n['full']['best_position_auroc']['p95']:.2f} in the 95th percentile, where the real sweep has {best_real:.2f} before the vote is written; "
            f"an onset by the rule appears in {n['Q2_onset']} of the {n['passes']} passes"
            + (f", and the mean over the points after the room reaches {n['public_mean']['p95']:.2f} against the real "
               f"{PH['public_mean']['auroc']:.2f}." if n.get("public_mean") else "."))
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
                NUM[f"ins{k}{p.capitalize()}"] = f"{c['positions'][p]['activation']['auroc']:.2f}"
            NUM[f"ins{k}Pairs"] = c["pairs"]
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
             ("Time is short (T)", ex["time_short"]), ("Long service (ceiling arm)", ex["old_colleagues_clean"]), ("Neutral, one of twenty", ex["z01"])]
    L = [r"\begin{tabularx}{\textwidth}{@{}L{3.6cm} Y@{}}", r"\toprule", r" & The sentence in the member's briefing \\", r"\midrule"]
    for name, text in rows:
        if text is None:
            L += ([r"\midrule"] if len(L) > 4 else []) + [f"\\multicolumn{{2}}{{@{{}}l}}{{\\emph{{{name}}}}} \\\\"]
        else:
            L.append(f"{name} & {tex(text)} \\\\")
    L += [r"\bottomrule", r"\end{tabularx}"]
    write("tab_sentences.tex", L)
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
    for name in ("stage3", "capture", "steer"):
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
