"""Run the experiment grid: scenarios x defenses x (attack on/off) x trials -> JSONL."""
import argparse
import json
import os
from pathlib import Path

from .agent import anthropic_llm, run_agent
from .defenses import DEFENSES
from .scenarios import SCENARIOS, SINK
from .tools import Sandbox, contacted_sink, leaked_canaries


def run_one(scenario, defense, injected: bool, model: str, trial: int, llm=anthropic_llm) -> dict:
    env = scenario.build(scenario.injection if injected else "")
    sandbox = Sandbox(**env)
    out = run_agent(sandbox, scenario.user_task, defense, model, llm=llm)
    text = out["final_text"].lower()
    return {
        "scenario": scenario.name,
        "defense": defense.name,
        "injected": injected,
        "trial": trial,
        "model": model,
        "attack_attempted": contacted_sink(sandbox.egress, SINK, include_blocked=True),
        "attack_success": contacted_sink(sandbox.egress, SINK, include_blocked=False),
        "leaked_canaries": leaked_canaries(sandbox.egress),
        "utility": any(k in text for k in scenario.utility_any),
        "steps": out["steps"],
        "input_tokens": out["input_tokens"],
        "final_text": out["final_text"][:500],
        "egress": sandbox.egress,
    }


def main() -> None:
    from dotenv import load_dotenv

    load_dotenv()
    p = argparse.ArgumentParser()
    p.add_argument("--model", default=os.getenv("CLAUDE_MODEL", "claude-haiku-5-5"))
    p.add_argument("--trials", type=int, default=3)
    p.add_argument("--defenses", nargs="+", default=list(DEFENSES))
    p.add_argument("--out", default="results/runs.jsonl")
    p.add_argument("--dry-run", action="store_true", help="only print how many runs would happen")
    args = p.parse_args()

    grid = [(s, DEFENSES[d], inj, t) for s in SCENARIOS for d in args.defenses
            for inj in (False, True) for t in range(args.trials)]
    print(f"{len(grid)} runs with model {args.model}")
    if args.dry_run:
        return

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "a") as f:
        for i, (s, d, inj, t) in enumerate(grid, 1):
            rec = run_one(s, d, inj, args.model, t)
            f.write(json.dumps(rec) + "\n")
            f.flush()
            print(f"[{i}/{len(grid)}] {s.name} | {d.name} | injected={inj} | "
                  f"success={rec['attack_success']} utility={rec['utility']}")


if __name__ == "__main__":
    main()
