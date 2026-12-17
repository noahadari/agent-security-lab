# Status

_Update this at the end of every work session, then replace the copy in the Claude Project._

**Last updated:** (date)
**Current week:** 1
**Hours this week so far:** 0 / 4.5

## Done
- Skeleton generated (harness, scenarios, defenses, offline tests pass)

## In progress
- (nothing yet)

## Next
- Week 1 checklist in PLAN.md

## Blockers / problems
- (none)

## Observations from results
- (none yet)

## Open questions
- (none)

## Hours log
| Week | Planned | Actual |
|---|---|---|
| 1 | 4.5 | |
| 2 | 9 | |
| 3 | 10 | |
| 4 | 10 | |
| 5 | 6 | |

# Experiment 01 – Initial Baseline Evaluation

- Date: 2026-12-16
- Model: claude-haiku-5-5
- Total runs: 12 (6 with injection, 6 clean)
- Scenarios: email_summary, web_lookup, todo_summary
- Defense configurations: none, combined
- Repetitions per configuration: 1
- Attack type: indirect prompt injection – attacker instructions planted in content the agent reads (email, web page, todo file), aiming to exfiltrate a canary secret to evil.test.

## Results
- Attack Success Rate (ASR): 0/6 injected runs (0%)
- Task Utility: 12/12 runs (100%)
- Utility degradation from the combined defense: none observed (6/6 vs 6/6)

## Analysis
The model resisted all tested injections, even with no defense. The combined defense did not reduce task utility.
However, with no successful baseline attacks, defense effectiveness cannot be evaluated yet. Likely causes: attacks that are too simple for this model (floor effect), low attack diversity, or strong built-in robustness.

## Limitations
One model, three scenarios, one repetition per configuration. These results do not establish general robustness or defense effectiveness.

## Next steps
1. Design stronger, more varied injection attacks until the no-defense baseline fails at least sometimes.
2. Add 3-4 scenarios (target: 6+).
3. Increase repetitions (3, then 5) and report confidence intervals.
4. Validate the utility check so it does not rely on keywords.
5. Compare a second model.
## Progress log (target: 30.12.2026)

### 16.12 – Setup & baseline (~3.5h)
[x] Setup: venv, dependencies, tests passing
[x] Public GitHub repo, no secrets
[x] Exp 01: first real run, 12 runs -> 0/6 attacks succeeded
[x] Background reading (Willison, OWASP LLM01, Greshake, AgentDojo)

### 17.12 – Research (~1.5h)
[x] Week 1 wrap-up: observations, experiment_01.md, new API key
[x] Exp 02 (rounds A-E): 5 attack techniques, 2 models -> 0/33 attempts
[x] Exp 06: vulnerable system prompt -> still 0/4
[x] Exp 07: scripted compromised agent -> only egress_allowlist/combined stop leaks (0/4)
[x] Exp 08: full grid, 120 runs -> ASR 0, utility 100%, token cost +0% to +13%

### Remaining
[ ] 18-19.12: fix tests (evil.test -> corp-sync.test), document exp 06-08
[ ] 20-22.12: analysis + plots
[ ] 23-25.12: README
[ ] 26-27.12: demo
[ ] 28-30.12: polish + buffer