"""Safe bootstrap entry point; mailbox actions are intentionally disabled."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def validate_config() -> None:
    path = ROOT / "config" / "folders.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    required = {"action", "finance", "bills", "career", "travel", "orders",
                "government", "marketing", "personal", "review", "github",
                "immigration", "payslip", "eutr", "ireland", "job_application"}
    missing = required - data.keys()
    if missing:
        raise SystemExit(f"Missing folder mappings: {', '.join(sorted(missing))}")
    if len(set(data.values())) != len(data):
        raise SystemExit("Folder mappings must be unique.")
    print("Configuration valid. No mailbox was accessed.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Outlook Inbox Zero")
    parser.add_argument("--check-config", action="store_true")
    args = parser.parse_args()
    if args.check_config:
        validate_config()
    else:
        parser.error("Mailbox processing is not enabled. Use --check-config.")


if __name__ == "__main__":
    main()
