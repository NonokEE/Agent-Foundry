"""CLI entry point for the Requirements Intelligence pipeline.

Usage:
    uv run python scripts/run_cli.py
    uv run python scripts/run_cli.py --profile fast
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Ensure src/ is on the path when running from the repo root
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Agent Foundry — Requirements Intelligence CLI")
    parser.add_argument(
        "--profile",
        default=None,
        help="Model profile name from config/model_profiles.yaml (overrides MODEL_PROFILE env var)",
    )
    args = parser.parse_args()

    # TODO(M2): Wire up the compiled graph and run the interview loop.
    #
    # from requirements_team.graph import build_graph
    # graph = build_graph()
    # config = {"configurable": {"thread_id": str(uuid.uuid4())}}
    # ...

    print("[Agent Foundry] Requirements Intelligence pipeline is not yet implemented.")
    print("Milestone M2 (Interview Agent) is the next step.")


if __name__ == "__main__":
    main()
