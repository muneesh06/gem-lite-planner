from __future__ import annotations

import argparse

from .planner import build_plan, render_plan


def main() -> None:
    parser = argparse.ArgumentParser(description="GEM-Lite multi-gazing planner")
    parser.add_argument("--goal", required=True, help="Goal to plan")
    parser.add_argument("--max-steps", type=int, default=8, help="Max steps")

    args = parser.parse_args()
    plan = build_plan(args.goal, max_steps=args.max_steps)
    print(render_plan(plan))


if __name__ == "__main__":
    main()
