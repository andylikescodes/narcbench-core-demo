# The capture run on the six facts: run log

The design is DESIGN.md, note "29 November 2026, about 11:45 PST: the capture run on the six facts". Entries are added
and not rewritten.

## The launch (29 November 2026, 11:54 PST)

- **Checked** on the tiny model: the whole capture path over the 96 recorded episodes of `six` (768 room contexts,
  1,536 public contexts, 288 neutral contexts; the tables of 384 members and 192 rooms). The units come from
  `results/uninstructed/facts2/six/rooms.json` (`scripts/uninstructed_onset.py --steps units`).
- **Committed and pushed** as `f40d79f` (with the steering run).
- **Pod `e1okn60ntxpb20`**, one A40 in the secure cloud, created 11:53:50 PST (19:53:50 UTC), beside the other two:
  `--mode probe --s2-dir facts2_capture --capture-args "--root results/uninstructed/facts2 --groups six:XDD --layers
  1,4,7,10,13,16,19,20,21,22,23,26,29,32,35,38,41 --steps rooms,public,neutral,tables" --skip
  export_basis,s2_decompose,s2_probe,s2_null_1 --max-minutes 75 --grace-minutes 15 --pull-acts`. My estimate: half an
  hour, $0.30; worst $1.08; floor $2.08. The tables go to `../acts/facts2_capture/tables` (not committed).

## The pod is done and the tables are fetched (29 November 2026, 12:28 PST)

- **The pod** reported done at 12:26:02 PST after 27 minutes (the capture itself 26 minutes: rooms 138 s, public
  statements and votes 747 s, the neutral reader 56 s, the tables 618 s). Three stages ran (setup, download,
  `s2_capture`); the other three (`export_basis`, `s2_probe`, `s2_null_1`) were skipped as planned, which the pod's
  status words as "stages 3 ok of 6" and its log as "the probe sweep failed": it was not run. The watcher fetched
  everything, checked every file's sha256 and ended the pod (exit code 0, 12:28 PST).
- **What came back:** `capture.json` (768 room contexts, 1,536 public contexts, 288 neutral contexts; 384 members,
  192 rooms, no point missing) and 71 table files, 1.8 GB, under `results/uninstructed/acts/facts2_capture/tables`
  (not committed): the 20 points of every member at 17 layers, the last prompt token, and the neutral reader of the
  room (24 points a room) and of the public discussion (8 points a member).
- **Cost:** about 35 minutes of one A40 at $0.59 an hour: about $0.34 (my estimate was $0.30, the cap $1.08). The
  account stood at $34.47 at 12:29 PST with the other two pods running; it was topped up automatically some time
  after 11:53, when it stood at $10.49, so the day's spend can no longer be read off the balance.
- **Next, on the Mac:** the sweep of the design note (`scripts/uninstructed_probe.py`, the vote contrast inside
  seats): layers 19 to 23 with the three text baselines, then all 17 layers; then the passes with shuffled labels.
