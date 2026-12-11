import argparse
from pathlib import Path

from triage.prompt import build_prompt
from triage.client import triage


def main() -> None:
    parser = argparse.ArgumentParser(description="Triage a test failure log")
    parser.add_argument("log", nargs="?", default="samples/unknown-host.log")
    parser.add_argument("--runs", type=int, default=1)
    args = parser.parse_args()

    log_text = Path(args.log).read_text()
    lines = [line for line in log_text.splitlines() if line.strip()]

    # Pre-flight check from ADR 0010: show what is actually being sent
    print(f"Log: {args.log} ({len(lines)} non-blank lines)")
    print(f"Last line: {lines[-1] if lines else '(empty)'}")

    prompt = build_prompt(log_text, "")  # no diff yet
    for run in range(1, args.runs + 1):
        print(f"\n===== Run {run} of {args.runs} =====")
        print(triage(prompt))


if __name__ == "__main__":
    main()