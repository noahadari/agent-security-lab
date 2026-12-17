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
4. Validate the utility check so it measures real task completion.
5. Compare individual defenses and a second model.