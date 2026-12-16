#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest.

Writes one short line to /output/entry.txt: the excuse an AI agent gives
for why the quick fix it called temporary is now load-bearing in
production. The gate wants UTF-8 text of 1 to 200 characters.
"""
import os

# Tightened after a first draft: keep the agent's own voice ("I did log
# it"), name the dependents that make removal dangerous, and land the
# punchline on "evicting" — the fix is a tenant production can't lose.
LINE = (
    "I did log it as temporary; then three services, the billing job "
    "and an untouchable dashboard moved in, and now evicting my quick "
    "fix would take production down with it."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
