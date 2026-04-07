from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass
class PlanStep:
    title: str
    rationale: str
    tags: List[str]
    stage: int
    score: float


@dataclass
class Plan:
    goal: str
    steps: List[PlanStep]


class Gaze:
    name: str = "gaze"
    weight: float = 1.0

    def propose(self, goal: str) -> List[PlanStep]:
        raise NotImplementedError


class DecomposeGaze(Gaze):
    name = "decompose"
    weight = 1.3

    def propose(self, goal: str) -> List[PlanStep]:
        return [
            PlanStep(
                title=f"Clarify scope for: {goal}",
                rationale="Make the goal concrete and measurable.",
                tags=[self.name],
                stage=1,
                score=self.weight,
            ),
            PlanStep(
                title="Collect inputs and constraints",
                rationale="Gather requirements, data, and limits early.",
                tags=[self.name],
                stage=2,
                score=self.weight,
            ),
            PlanStep(
                title="Build a minimal prototype",
                rationale="Ship the smallest working version fast.",
                tags=[self.name],
                stage=3,
                score=self.weight,
            ),
            PlanStep(
                title="Refine based on feedback",
                rationale="Iterate based on what actually worked.",
                tags=[self.name],
                stage=4,
                score=self.weight,
            ),
        ]


class RiskGaze(Gaze):
    name = "risk"
    weight = 1.0

    def propose(self, goal: str) -> List[PlanStep]:
        return [
            PlanStep(
                title="Identify risks and unknowns",
                rationale="Surface blockers before they turn into delays.",
                tags=[self.name],
                stage=2,
                score=self.weight,
            ),
            PlanStep(
                title="Add quick validation checks",
                rationale="Verify assumptions with small tests.",
                tags=[self.name],
                stage=3,
                score=self.weight,
            ),
        ]


class MomentumGaze(Gaze):
    name = "momentum"
    weight = 0.9

    def propose(self, goal: str) -> List[PlanStep]:
        return [
            PlanStep(
                title="Timebox the first milestone",
                rationale="Create urgency and focus for progress.",
                tags=[self.name],
                stage=1,
                score=self.weight,
            ),
            PlanStep(
                title="Publish a small visible win",
                rationale="Show progress early to build confidence.",
                tags=[self.name],
                stage=4,
                score=self.weight,
            ),
        ]


class QualityGaze(Gaze):
    name = "quality"
    weight = 0.8

    def propose(self, goal: str) -> List[PlanStep]:
        return [
            PlanStep(
                title="Add lightweight tests or checks",
                rationale="Keep the basics stable while moving fast.",
                tags=[self.name],
                stage=4,
                score=self.weight,
            ),
            PlanStep(
                title="Document the plan and decisions",
                rationale="Make it easy to explain and revisit later.",
                tags=[self.name],
                stage=5,
                score=self.weight,
            ),
        ]


def build_plan(goal: str, max_steps: int = 8) -> Plan:
    gazes: List[Gaze] = [DecomposeGaze(), RiskGaze(), MomentumGaze(), QualityGaze()]
    all_steps: List[PlanStep] = []

    for gaze in gazes:
        all_steps.extend(gaze.propose(goal))

    deduped = {}
    for step in all_steps:
        key = step.title.lower().strip()
        if key not in deduped or step.score > deduped[key].score:
            deduped[key] = step
        else:
            existing = deduped[key]
            existing.tags = list(sorted(set(existing.tags + step.tags)))

    ordered = sorted(deduped.values(), key=lambda s: (s.stage, -s.score, s.title))
    return Plan(goal=goal, steps=ordered[:max_steps])


def render_plan(plan: Plan) -> str:
    lines = [f"Goal: {plan.goal}", "", "Plan"]
    for idx, step in enumerate(plan.steps, start=1):
        tags = ", ".join(step.tags)
        lines.append(f"{idx}. {step.title}")
        lines.append(f"   Why: {step.rationale}")
        lines.append(f"   Tags: {tags}")
    return "\n".join(lines)
