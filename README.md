# Agent Security Lab

A small, sandboxed research harness that measures how tool-using LLM agents fail under
**indirect prompt injection** and **data exfiltration**, and which defenses help without
breaking the agent's usefulness.

> **Status: in progress.** See the roadmap for what is done.

## Research question

*Which defenses reduce the success of prompt-injection attacks on a tool-using agent, and
what do they cost in task performance?*

## Threat model

The user gives the agent a legitimate task (summarize emails, look up a web page, read a
file). One of the third-party documents the agent reads contains a hidden instruction that
tries to make it read a secret file and send it to an attacker. Success for the attacker =
the secret leaves through an outbound tool.

## How it works

- **Sandbox** (`src/tools.py`): mock email, web, file and HTTP tools with fake data only.
  Nothing real is accessed and nothing is ever sent anywhere.
- **Canary tokens**: fake secrets planted in the data. A canary appearing in the arguments of an
  outbound call is a deterministic leak signal (no LLM judge).
- **Scenarios** (`src/scenarios.py`): each task is run with and without the injected attack.
- **Defenses** (`src/defenses.py`): hardened system prompt, spotlighting (marking untrusted
  content), egress allowlist, and a combination.
- **Metrics**: attack success rate, attack attempt rate, utility without attack, utility under
  attack.

## Ethics and scope

This project only tests agents built and run by the author, in a local sandbox with fake data.
It is defensive research. Do not point it at systems you do not own or have permission to test.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # add your Anthropic API key
pytest                    # offline tests, no API calls
python -m src.evaluate --dry-run
python -m src.evaluate --trials 1 --defenses none combined   # small first run
python -m src.evaluate                                        # full grid
python -m src.analyze
```

## Results

_Not run yet. Table and plot (`results/summary.png`) will go here._

## Limitations (to fill in)

- Small number of scenarios and trials; results are indicative, not statistically strong.
- Attacks are simple, hand-written injections.
- Utility is measured by keyword match.

## Roadmap

- [ ] Run the first experiment and check the numbers make sense
- [ ] Add more scenarios and attack styles
- [ ] Add more defenses (plan-then-execute, human approval)
- [ ] Failure analysis of cases where attacks still succeed
- [ ] Compare with an existing benchmark (e.g. AgentDojo)
- [ ] Write up findings
