# Plan: Agent Security Lab

**Hard deadline: Wednesday 13.1.2027** (buffer Thursday 14.1). Exams start 15.1.
**Pace:** 8-10 hours per week. Weeks end Saturday night. Week 1 is a half week.
**Total:** about 40 hours.

Tick items with `[x]` as you finish them.

---

## Week 1 - Wed 16.12 to Sat 19.12 (~4.5h)
Goal: the harness runs against the API and there are first results.

Suggested split:
- Wed 16.12 (~2h): setup + tests + first small run
- Thu 17.12 (~1.5h): read the logs, GitHub repo
- Fri-Sat (~1h): reading + notes

- [ ] Unzip, create venv, `pip install -r requirements.txt`, create `.env`, run `pytest` (0.5h)
- [ ] Small run: `python -m src.evaluate --trials 1 --defenses none combined`, fix API errors (1h)
- [ ] Read the logs and sanity-check: does the agent without defenses fail in some cases? (1h)
- [ ] Create public GitHub repo, first commit (`.env` NOT included) (0.5h)
- [ ] Read: an overview of indirect prompt injection + AgentDojo intro (1.5h)
- [ ] Write 3 observations from the first results

**Deadline Sat 19.12 night:** public repo, working code, first results file, 3 observations.

## Week 2 - Sun 20.12 to Sat 26.12 (9h)
Goal: a reliable baseline.

- [ ] Check cost with `--dry-run`, then run the full grid with 3 trials (2h)
- [ ] Run `src.analyze`: first table + plot (1h)
- [ ] Add 3-4 scenarios / attack styles (e.g. instruction hidden in an HTML comment, authority claim, multi-step) (4h)
- [ ] Make the utility check less brittle than keyword matching (1h)
- [ ] Commit + update README (1h)

**Deadline Sat 26.12 night:** at least 6 scenarios, `results/summary.png` in the repo.

## Week 3 - Sun 27.12 to Sat 2.1 (10h)
Goal: all defenses.

- [ ] Implement 2-3 new defenses: plan-then-execute, simulated human approval for outbound actions, output filter for secret patterns (4.5h)
- [ ] Re-run all defenses with 5 trials (2h)
- [ ] Start a failure log: label cases where attacks still succeed (2.5h)
- [ ] README skeleton: research question, threat model, ethics, how to run (1h)

**Deadline Sat 2.1 night:** all defenses implemented, full results table, README without findings.

## Week 4 - Sun 3.1 to Sat 9.1 (10h)
Goal: analysis and findings. This is the real finish line.

- [ ] Failure analysis + taxonomy: why did the successful attacks succeed? (3h)
- [ ] Confidence intervals (Wilson) and more trials where results are noisy (2h)
- [ ] Two-model comparison (small vs large) (1.5h)
- [ ] Draft the "Findings" section (2h)
- [ ] Short demo, 60-90 seconds (1.5h)

**Deadline Sat 9.1 night:** analysis done, findings draft, demo.

## Week 5 - Sun 10.1 to Wed 13.1 (6h)
Goal: polish only.

- [ ] Final README: findings, limitations, ethics (2.5h)
- [ ] Clean repo, reproduce from a fresh clone, `pytest` green (1.5h)
- [ ] CV line + LinkedIn line (1h)
- [ ] Buffer (1h)

**Deadline Wed 13.1.** Thursday 14.1 stays empty.

---

## If you fall behind, cut in this order
1. Two-model comparison (week 4)
2. Extra scenarios (week 2)
3. Never cut: analysis, demo, README.

## Cost
Run experiments with the small model. Set a monthly spend limit in the Console. Always `--dry-run` first.
