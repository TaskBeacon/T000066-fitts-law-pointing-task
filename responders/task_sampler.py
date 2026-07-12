from __future__ import annotations
from dataclasses import dataclass
from typing import Any
from psyflow.sim.contracts import Action,Feedback,Observation,SessionInfo
@dataclass
class TaskSamplerResponder:
 continue_key:str="space"; hit_rate:float=.95; rt_base_s:float=.18; rt_per_bit_s:float=.08
 def __post_init__(self): self._rng:Any=None
 def start_session(self,session:SessionInfo,rng:Any): self._rng=rng
 def on_feedback(self,fb:Feedback): return None
 def end_session(self): self._rng=None
 def act(self,obs:Observation)->Action:
  keys=[str(k) for k in (obs.valid_keys or [])]
  if not keys:return Action(key=None,rt_s=None)
  factors=dict(getattr(obs,"task_factors",{}) or {}); stage=str(factors.get("stage",getattr(obs,"phase","")))
  if stage in {"instruction","good_bye"}: return Action(key=self.continue_key if self.continue_key in keys else keys[0],rt_s=.05)
  draw=float(self._rng.random()) if hasattr(self._rng,"random") else 0.0
  if draw>self.hit_rate:return Action(key=None,rt_s=None)
  rt=self.rt_base_s+self.rt_per_bit_s*float(factors.get("index_of_difficulty",1.0)); return Action(key=str(factors.get("active_target",keys[0])),rt_s=rt)

