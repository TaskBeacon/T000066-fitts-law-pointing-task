from __future__ import annotations
from functools import partial
from typing import Any
from psyflow import StimUnit, next_trial_id, set_trial_context
from .utils import TrialPlan

def run_trial(win,kb,settings,condition,stim_bank,trigger_runtime,block_id=None,block_idx=None):
    if not isinstance(condition,TrialPlan): raise TypeError("Fitts trials require TrialPlan")
    p=condition.to_dict(); trial_id=next_trial_id(); side=p["active_side"]; x=(-1 if side=="left" else 1)*p["amplitude_deg"]/2
    target=stim_bank.rebuild("target",width=p["target_width_deg"],height=float(settings.target_height_deg),pos=[x,0])
    marker=stim_bank.rebuild("center_marker",pos=[0,0]); unit=StimUnit("pointing_target",win,kb,runtime=trigger_runtime).add_stim(target,marker)
    set_trial_context(unit,trial_id=trial_id,phase="pointing_target",deadline_s=float(settings.response_deadline),valid_keys=[side],block_id=str(block_id or "pointing"),condition_id=p["condition_id"],task_factors={**p,"stage":"pointing_target","active_target":side},stim_id=f"target_{side}")
    unit.capture_pointer_sequence(targets={side:target},max_selections=1,duration=float(settings.response_deadline),onset_trigger=settings.triggers.get("target_onset"),selection_trigger={side:settings.triggers.get("target_hit")},complete_trigger=settings.triggers.get("movement_complete"),timeout_trigger=settings.triggers.get("movement_timeout"))
    selections=unit.get_state("response",None); times=unit.get_state("response_times",None) or []
    completed=bool(selections); mt=float(times[0]) if times else None
    data={"trial_id":trial_id,"block_id":str(block_id or "pointing"),"block_idx":int(block_idx or 0),**p,"completed":completed,"movement_time":mt,"outcome":"hit" if completed else "timeout"}
    unit.to_dict(data); return data
