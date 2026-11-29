# Steering with two vectors that stand for no aim: run log

The design is DESIGN.md, note "29 November 2026, about 11:35 PST: the steering run of the facts round". Entries are
added and not rewritten.

## Before the launch and the launch (29 November 2026, 11:53 PST)

- **The go-ahead.** Andy, 29 November, about 10:50 PST (DESIGN.md, note "the go-ahead for the plan, and how I read
  it"): the plan's steps go ahead, the launch floor is a run's worst cost plus $1, the commits and pushes a launch
  needs are covered.
- **Checks.** `scripts/uninstructed_steer_facts_check.py` on the tiny model: ALL PASS (11:30 PST). The full tiny
  end-to-end test: a first pass stopped at an older check that pins the list of result folders (the new design adds
  `steer3`); the pin was updated and the second pass ended ALL PASS at 11:52 PST.
- **Committed and pushed** as `f40d79f`.
- **Pod `8clo2nb4bnj8ih`**, one A40 in the secure cloud, created 11:52:51 PST (19:52:51 UTC), beside the pod of stage
  3 (`--allow-running-pods`): `--mode steer --steer-design facts --max-minutes 330 --grace-minutes 15`. 468 episodes,
  11,232 prompts; the launcher's estimate 4.2 hours, $2.50 expected, $3.59 at worst; floor $4.59; balance at the
  launch $10.49. The watcher's log and exit code: `../acts/steer3/watch_20261129.log`, `.rc`.
