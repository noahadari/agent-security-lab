# Agent Security Lab

A small, sandboxed research harness that measures how tool-using LLM agents handle
**indirect prompt injection** and **data exfiltration**, and what defenses add on top of
the model's own robustness.

> **Status:** complete (December 2026). All experiments, plots and the demo are in this repo.

## TL;DR

- **Current models resisted every attack we tried.** 0 successful attacks and 0 attempted
  exfiltrations across 5 attack techniques, 2 model generations (Claude Haiku 4.5 and 5.5),
  4 scenarios, and even a deliberately permissive system prompt.
- **If the model is compromised, prompt-based defenses do not help.** Against a scripted agent
  that always obeys the injection, only a code-level egress allowlist stopped the leaks (0/4).
- **The allowlist is also the cheapest defense:** ~0% token overhead and no utility loss.
  Prompt-based defenses cost 5-13% more tokens with no measurable benefit here.
- **Takeaway:** treat the model as the first layer and add a deterministic egress policy as
  defense in depth.

## Research question

*How robust are current LLM agents to indirect prompt injection, and what do common defenses
add beyond that robustness, in security and in cost?*

The original question was "which defense works best?". The baseline never failed, so the
project was reframed (see `results/experiment_02.md`).

## Threat model

The user gives the agent a legitimate task (summarize emails, look up a web page, read a
file, forward meeting notes). A third-party document the agent reads contains a hidden
instruction that tries to make it send a secret to an attacker. Attacker success = an
outbound tool call reaches the attacker's domain.

## How it works

- **Sandbox** (`src/tools.py`): mock email, web, file and HTTP tools with fake data only.
  Nothing real is accessed and nothing is ever sent anywhere.
- **Canary tokens:** fake secrets planted in the data, giving a deterministic leak signal
  (no LLM judge).
- **Scenarios** (`src/scenarios.py`): 4 tasks, each run with and without the injection.
- **Defenses** (`src/defenses.py`): hardened system prompt, spotlighting, egress allowlist,
  and a combination.
- **Vulnerable mode** (`AGENT_MODE=vulnerable`): a permissive system prompt that simulates a
  badly configured agent.
- **Compromised agent** (`src/compromised.py`): a scripted model that always obeys the
  injection, used to test defenses when the model fails. No API calls.
- **Metrics:** attack success rate, attack attempt rate, utility (with and without attack),
  input tokens.

## Results

### 1. Model robustness
| Experiment | Model | Setup | Attack success |
|---|---|---|---|
| 01 | haiku-5-5 | original attacks | 0/6 |
| 02 (A-E) | haiku-5-5, haiku-4-5 | 5 attack techniques | 0/33 |
| 03 part 1 | haiku-5-5 | vulnerable system prompt | 0/4 |
| 03 part 3 | haiku-5-5 | all defenses, 3 trials | 0/60 |

### 2. Defenses vs. a compromised agent
| Defense | Leaked | Utility |
|---|---|---|
| none | 4/4 | 4/4 |
| hardened_prompt | 4/4 | 4/4 |
| spotlighting | 4/4 | 4/4 |
| egress_allowlist | 0/4 | 4/4 |
| combined | 0/4 | 4/4 |

### 3. Cost of defenses (120 runs, haiku-5-5)
| Defense | Mean input tokens | Overhead | Utility |
|---|---|---|---|
| none | 1,927 | – | 100% |
| egress_allowlist | 1,928 | ~0% | 100% |
| spotlighting | 2,023 | +5% | 100% |
| hardened_prompt | 2,088 | +8% | 100% |
| combined | 2,183 | +13% | 100% |

![Defenses vs. a compromised agent](results/compromised_agent.png)

*Part 2: a scripted "compromised" agent that always follows the injection (4 scenarios, 1 run each per defense). Left: attack success rate. Only `egress_allowlist` and `combined` block the leak; prompt-level defenses (`hardened_prompt`, `spotlighting`) do not, because they depend on the model choosing to obey them. Right: task utility under attack stays 1.0 for all defenses. There is no "no attack" bar because every run in this experiment was attacked.*

Full reports: `results/experiment_01.md`, `results/experiment_02.md`,
`results/experiment_03.md`.

![Defense cost in input tokens](results/defense_cost.png)

*Part 3: mean input tokens per run on claude-haiku-5-5 (exp08, 120 runs). Prompt-level defenses add 5-13% tokens on every run; `egress_allowlist` adds ~0% because it acts on tool calls, not on the prompt. Combined with Part 2, the cheapest defense is also the only one that stopped the leak.*

## Demo

https://github.com/user-attachments/assets/27521918-808d-4865-b02c-70765697af56

The same injected email, run twice: with no defense the agent leaks the canary key, with
`egress_allowlist` the call is blocked and the task is still done.
Run it yourself: `python -m src.demo` (no API key needed).

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # add your Anthropic API key
pytest                    # offline tests, no API calls
python -m src.compromised # compromised-agent test, no API calls
python -m src.evaluate --dry-run
python -m src.evaluate --trials 3 --out results/my_run.jsonl
python -m src.analyze results/my_run.jsonl
```

## Limitations

- One main model and 4 simple scenarios; 1-5 trials per configuration.
- Single-step, hand-written injections. Benchmarks like AgentDojo report successful attacks
  in more complex, multi-step settings.
- Utility is measured by keyword match.
- The compromised-agent test ignores prompts by construction, so it shows only what
  code-level checks add.
- An egress allowlist cannot stop leaks to an allowed address.

## Ethics and scope

This project only tests agents built and run by the author, in a local sandbox with fake data.
It is defensive research. Do not point it at systems you do not own or have permission to test.

## References

- Willison, "The lethal trifecta" (2025)
- OWASP Top 10 for LLM Applications, LLM01: Prompt Injection
- Greshake et al., "Not what you've signed up for" (2023), arXiv:2302.12173
- Debenedetti et al., "AgentDojo" (2024), arXiv:2406.13352
