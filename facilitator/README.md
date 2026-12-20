# Facilitator notes

The full plan (run sheet, talking points, expected questions) is in the workshop plan doc.
This page covers what is specific to running it from these two repos.

## Schedule with laptops for everyone

Everyone has Claude Code Pro, so participants run the baseline and the final stage themselves and
spend the rest of their hands-on time on their own course. Running all six stages each would risk
the Pro 5-hour usage limit and would mostly mean watching a spinner.

| Time | Min | What happens | Who runs Claude |
| --- | --- | --- | --- |
| 0:00 | 10 | Opening, poll, empty scoreboard | — |
| 0:10 | 20 | Industry context, ADLC, how the agent loop works | — |
| 0:30 | 15 | **stage-0** baseline: everyone runs the demo prompt, then `score.py` | Everyone |
| 0:45 | 10 | **stage-1** CLAUDE.md, run on the projector | You |
| 0:55 | 15 | Exercise 1: CLAUDE.md for your own course | Everyone, own repo |
| 1:10 | 15 | **stage-2** skills (`/new-assignment`, then `/grade submissions/ex1/student_042`) | You |
| 1:25 | 10 | Exercise 2: a first skill | Everyone, own repo |
| 1:35 | 10 | Break | — |
| 1:45 | 10 | **stage-3** student-simulator + plan mode | You |
| 1:55 | 15 | **stage-4** hooks: everyone switches and runs the prompt again, then `score.py` | Everyone |
| 2:10 | 10 | Exercise 3 or 4: a subagent or a hook (their choice) | Everyone, own repo |
| 2:20 | 5 | **stage-5** the plugin: everyone installs it with one command | Everyone |
| 2:25 | 10 | What this means for our teaching | — |
| 2:35 | 25 | Q&A | — |

While participants wait for a run, keep talking: walk through what Claude is doing on your screen.

## Before the day

- [ ] Create both GitHub repos and make them public (see "Publishing" below)
- [ ] Send participants the setup steps from the main README, and ask them to run `preflight.sh`
- [ ] Ask who uses Windows: they need WSL with Ubuntu, and that takes longer than 10 minutes to set up
- [ ] Rehearse every stage at least 3 times with the demo prompt; log the real scores below
- [ ] Record one full run of every stage as a backup video
- [ ] Check that `/plugin install cs-teaching --marketplace MatanFc/claude-workshop-kit` works on a clean machine

## Score log from rehearsal

| Stage | Run 1 | Run 2 | Run 3 | Notes |
| --- | --- | --- | --- | --- |
| stage-0 | /8 | /8 | /8 | |
| stage-1 | /8 | /8 | /8 | |
| stage-2 | /8 | /8 | /8 | |
| stage-3 | /8 | /8 | /8 | |
| stage-4 | /8 | /8 | /8 | |

## A risk to check in rehearsal: the baseline may score high

The repo already contains `ex1-processes`, with a Hebrew handout, a strict Makefile and a rubric.
Claude reads the repo, so even with no configuration it may copy those patterns and score 4–5/8.

If that happens, don't hide it. It is a real lesson: a well-organised repo is context too, and
CLAUDE.md is for what the code can't show (forbidden calls, why `_exit` matters, rubric rules).
The criteria a baseline usually still misses are 3 (sanitizers clean), 7 (edge-case tests) and
8 (no ambiguities). The bigger visible difference is in *process*: at stage-4 Claude can't finish
until `make check` passes, and the simulator finds gaps in the handout before students do.

## Things that go wrong

| Symptom | Fix |
| --- | --- |
| A stage's skills or hooks don't appear | Start a new session after `stage.sh` (`/exit`, then `claude`) |
| Hooks fail with `python3: not found` | macOS: `xcode-select --install`. Windows: use WSL |
| Project permissions or hooks ignored | Claude Code asks to trust the folder on first run; answer yes |
| "Usage limit reached" | Switch to Sonnet (`/model sonnet`); show the rest on the projector |
| `stage.sh` says no branch | Run it from inside `os-course-demo` |

## Publishing

The repos were built with these names. Change them in the main README and here if you pick others.

```
cd os-course-demo
gh repo create MatanFc/os-course-demo --public --source . --push
git push origin --all

cd ../claude-workshop-kit
gh repo create MatanFc/claude-workshop-kit --public --source . --push
```

`main` in `os-course-demo` is the same as `stage-0`, so a fresh clone starts at the baseline.
