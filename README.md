![GEM-Lite Planner](assets/banner.svg)

# GEM-Lite Planner

A simple multi-gazing planner that combines several "views" to produce a clean plan.

**What is multi-gazing?**
- Each gaze proposes steps from a different perspective.
- The planner merges them into a short, useful plan.

## Quickstart

```bash
python -m gem_lite.cli --goal "Build a clean AI portfolio" --max-steps 8
```

## Gaze types

- `decompose` for breaking down the goal
- `risk` for surfacing unknowns
- `momentum` for early wins
- `quality` for stability and clarity

## Why it is useful

This is a basic, readable planning demo you can extend with real LLM calls later.
