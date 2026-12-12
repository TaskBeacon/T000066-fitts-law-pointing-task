from psyflow import StimUnit, next_trial_id, set_trial_context

from .utils import TrialPlan


def run_trial(win, kb, settings, condition, stim_bank, trigger_runtime, block_id="pointing", block_idx=0):
    if not isinstance(condition, TrialPlan):
        raise TypeError("Fitts trials require TrialPlan")
    p = condition.to_dict()
    trial_id = next_trial_id()
    side = p["active_side"]
    duration = float(settings.response_deadline)
    target = stim_bank.rebuild(
        "target", width=p["target_width_deg"], height=float(settings.target_height_deg),
        pos=[p["target_x_deg"], 0],
    )
    unit = StimUnit("pointing_target", win, kb, runtime=trigger_runtime)
    unit.add_stim(target, stim_bank.get("center_marker"))
    set_trial_context(
        unit, trial_id=trial_id, phase="pointing_target", deadline_s=duration,
        valid_keys=[side], block_id=block_id, condition_id=p["condition_id"],
        task_factors={**p, "stage": "pointing_target", "active_target": side},
        stim_id=f"target_{side}",
    )
    unit.capture_pointer_sequence(
        targets={side: target}, max_selections=1, duration=duration,
        onset_trigger=settings.triggers["target_onset"],
        selection_trigger={side: settings.triggers["target_hit"]},
        complete_trigger=settings.triggers["movement_complete"],
        timeout_trigger=settings.triggers["movement_timeout"],
    )
    completed = bool(unit.get_state("completed", False))
    data = {
        "trial_id": trial_id, "block_id": block_id, "block_idx": block_idx, **p,
        "subject_id": settings.subject_id, "run_mode": settings.run_mode,
        "schedule_seed": settings.plan_seed, "completed": completed, "timed_out": not completed,
        "movement_time": unit.get_state("first_rt", None) if completed else None,
        "outcome": "hit" if completed else "timeout",
    }
    unit.to_dict(data)
    return data
