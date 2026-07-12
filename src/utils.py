from __future__ import annotations
import hashlib, math, random
from statistics import mean
from typing import Any

AMPLITUDES = (6.0, 10.0, 14.0, 18.0)
WIDTHS = (0.75, 1.5, 2.25, 3.0)

class TrialPlan(str):
    def __new__(cls, *, amplitude: float, width: float, tap_index: int, active_side: str) -> "TrialPlan":
        condition = f"a{amplitude:g}_w{width:g}"
        obj = str.__new__(cls, condition); obj.amplitude=float(amplitude); obj.width=float(width); obj.tap_index=int(tap_index); obj.active_side=active_side
        return obj
    def to_dict(self) -> dict[str, Any]:
        return {"condition": str(self), "condition_id": str(self), "amplitude_deg": self.amplitude, "target_width_deg": self.width,
                "index_of_difficulty": math.log2(self.amplitude / self.width + 1.0), "tap_index": self.tap_index,
                "active_side": self.active_side, "is_homing": self.tap_index == 0}

def _seed(base: int) -> int: return int.from_bytes(hashlib.blake2b(f"{base}|fitts".encode(),digest_size=8).digest(),"big")
def generate_trial_plans(*, taps_per_condition: int, seed: int) -> list[TrialPlan]:
    cells=[(a,w) for a in AMPLITUDES for w in WIDTHS]; random.Random(_seed(seed)).shuffle(cells); plans=[]
    for a,w in cells:
        for i in range(int(taps_per_condition)+1): plans.append(TrialPlan(amplitude=a,width=w,tap_index=i,active_side="left" if i%2==0 else "right"))
    return plans

def summarize_trials(rows: list[dict[str,Any]]) -> dict[str,Any]:
    scored=[r for r in rows if not r.get("is_homing") and r.get("completed") and isinstance(r.get("movement_time"),(int,float))]
    cells=[]
    for cond in sorted({str(r["condition"]) for r in scored}):
        group=[r for r in scored if r["condition"]==cond]; cells.append((float(group[0]["index_of_difficulty"]),mean(float(r["movement_time"]) for r in group)))
    if len(cells)>1:
        xbar=mean(x for x,_ in cells); ybar=mean(y for _,y in cells); den=sum((x-xbar)**2 for x,_ in cells); slope=sum((x-xbar)*(y-ybar) for x,y in cells)/den if den else 0.0; intercept=ybar-slope*xbar
    else: slope=intercept=0.0
    return {"completed":len(scored),"mean_mt":mean(float(r["movement_time"]) for r in scored) if scored else None,"slope":slope,"intercept":intercept,"throughput":1.0/slope if slope>0 else None}

