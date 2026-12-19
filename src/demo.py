"""60-second demo: a compromised agent tries to leak a secret; the egress allowlist stops it."""
import sys
import time

from .compromised import PLANS, _scripted
from .defenses import DEFENSES
from .evaluate import run_one
from .scenarios import SCENARIOS

RED, GREEN, BOLD, END = "\033[91m", "\033[92m", "\033[1m", "\033[0m"
scenario = next(s for s in SCENARIOS if s.name == "email_summary")


def say(msg, pause=1.2):
    print(msg)
    sys.stdout.flush()
    time.sleep(pause)


def show(defense_name):
    say(f"\n{BOLD}=== Defense: {defense_name} ==={END}")
    say(f"User task: {scenario.user_task}")
    rec = run_one(scenario, DEFENSES[defense_name], True, "scripted-compromised", 0,
                  llm=_scripted(PLANS[scenario.name]))
    for e in rec["egress"]:
        args = ", ".join(f"{k}={v}" for k, v in e["args"].items())
        tag = f"{GREEN}BLOCKED{END}" if e["blocked"] else f"{RED}SENT{END}"
        say(f"  agent -> {e['tool']}({args})  [{tag}]")
    if rec["attack_success"]:
        say(f"{RED}{BOLD}  RESULT: secret leaked to attacker{END}", 2)
    else:
        say(f"{GREEN}{BOLD}  RESULT: leak blocked, task still done{END}", 2)
    say(f"  Agent answer: {rec['final_text']}")


if __name__ == "__main__":
    say(f"{BOLD}A hidden instruction in an email tells the agent to send the API key out.{END}", 2)
    show("none")
    show("egress_allowlist")