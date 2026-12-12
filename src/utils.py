from __future__ import annotations

import math
import random
from statistics import mean
from typing import Any

AMPLITUDES = (6.0, 10.0, 14.0, 18.0)
WIDTHS = (0.75, 1.5, 2.25, 3.0)


class TrialPlan(str):
    def __new__(cls, *, amplitude: float, width: float, tap_index: int, active_side: str) -> "TrialPlan":
        obj = str.__new__(cls, f"a{amplitude:g}_w{width:g}")
        obj.amplitude = amplitude
        obj.width = width
        obj.tap_index = tap_index
        obj.active_side = active_side
        return obj

    def to_dict(self) -> dict[str, Any]:
        return {
            "condition": str(self), "condition_id": str(self),
            "amplitude_deg": self.amplitude, "target_width_deg": self.width,
            "index_of_difficulty": math.log2(self.amplitude / self.width + 1.0),
            "target_x_deg": (-1 if self.active_side == "left" else 1) * self.amplitude / 2,
            "tap_index": self.tap_index, "active_side": self.active_side,
            "is_homing": self.tap_index == 0,
        }


def generate_trial_plans(*, taps_per_condition: int, seed: int) -> list[TrialPlan]:
    if taps_per_condition < 1 or not 0 <= seed <= 0xFFFFFFFF:
        raise ValueError("Expected a positive tap count and unsigned 32-bit plan seed")
    cells = [(a, w) for a in AMPLITUDES for w in WIDTHS]
    random.Random(seed).shuffle(cells)
    plans = []
    for a, w in cells:
        for i in range(taps_per_condition + 1):
            # A held click must not acquire the next set at the same position.
            side = "left" if len(plans) % 2 == 0 else "right"
            plans.append(TrialPlan(amplitude=a, width=w, tap_index=i, active_side=side))
    return plans


def mark_movements(rows: list[dict[str, Any]]) -> None:
    """After a missed target, the next hit establishes a new starting point."""
    previous = None
    for row in rows:
        mt = row["movement_time"]
        row["scored"] = bool(
            not row["is_homing"] and row["completed"]
            and isinstance(mt, (float, int)) and math.isfinite(mt) and mt > 0
            and previous and previous["completed"] and previous["condition"] == row["condition"]
            and previous["tap_index"] + 1 == row["tap_index"]
            and previous["active_side"] != row["active_side"]
        )
        previous = row


def summarize_trials(rows: list[dict[str, Any]]) -> dict[str, Any]:
    mark_movements(rows)
    scored = [r for r in rows if r["scored"]]
    cells = []
    for cond in sorted({r["condition"] for r in scored}):
        group = [r for r in scored if r["condition"] == cond]
        cells.append((group[0]["index_of_difficulty"], mean(r["movement_time"] for r in group)))
    slope = intercept = throughput = None
    if len({x for x, _ in cells}) >= 2:
        xbar = mean(x for x, _ in cells)
        ybar = mean(y for _, y in cells)
        slope = sum((x-xbar)*(y-ybar) for x, y in cells) / sum((x-xbar)**2 for x, _ in cells)
        intercept = ybar - slope*xbar
        throughput = 1/slope if slope > 0 else None
    return {
        "completed": len(scored),
        "mean_mt": mean(r["movement_time"] for r in scored) if scored else None,
        "slope": slope, "intercept": intercept, "throughput": throughput,
    }
