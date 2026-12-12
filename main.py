from contextlib import nullcontext
from functools import partial
from pathlib import Path

import pandas as pd
from psychopy import core
from psyflow import (
    BlockUnit, StimBank, StimUnit, SubInfo, TaskSettings, context_from_config, initialize_exp,
    initialize_triggers, load_config, parse_task_run_options, runtime_context,
)
from src import generate_trial_plans, run_trial, summarize_trials

MODES = ("human", "qa", "sim")
DEFAULT_CONFIG_BY_MODE = {
    "human": "config/config.yaml", "qa": "config/config_qa.yaml", "sim": "config/config_scripted_sim.yaml",
}


def fmt(v):
    return "--" if v is None else f"{v:.3f}"


def run(options):
    root = Path(__file__).resolve().parent
    cfg = load_config(str(options.config_path))
    if options.mode == "human" and ("qa" in cfg["raw"] or "sim" in cfg["raw"]):
        raise ValueError("Human runs cannot use diagnostic configs")
    ctx = None
    if options.mode in ("qa", "sim"):
        ctx = context_from_config(task_dir=root, config=cfg, mode=options.mode)
    with runtime_context(ctx) if ctx is not None else nullcontext():
        settings = TaskSettings.from_dict(cfg["task_config"])
        plans = generate_trial_plans(taps_per_condition=int(settings.taps_per_condition), seed=int(settings.plan_seed))
        if (len(plans) != settings.total_trials or settings.total_blocks != 1
                or settings.trial_per_block != len(plans) or set(plans) != set(settings.conditions)):
            raise ValueError("Fitts plan must match the configured block length and conditions")
        if ctx is not None:
            out = ctx.output_dir
            out.mkdir(parents=True, exist_ok=True)
            settings.save_path = str(out)
            subject = {"subject_id": "qa" if options.mode == "qa" else str(ctx.session.participant_id or "sim")}
        else:
            subject = SubInfo(cfg["subform_config"]).collect()
        settings.add_subinfo(subject)
        settings.run_mode = options.mode
        if options.mode == "qa":
            settings.res_file = str(out / "qa_trace.csv")
            settings.log_file = str(out / "qa_psychopy.log")
            settings.json_file = str(out / "qa_settings.json")
        settings.triggers = cfg["trigger_config"]
        tr = initialize_triggers(mock=True) if ctx is not None else initialize_triggers(cfg)
        win, kb = initialize_exp(settings)
        bank = StimBank(win, cfg["stim_config"]).preload_all()
        settings.save_to_json()
        tr.send(settings.triggers["experiment_start"])
        StimUnit("instruction", win, kb, runtime=tr).add_stim(bank.get("instruction")).wait_and_continue()
        rows = []
        block = BlockUnit(block_id="pointing", block_idx=0, settings=settings, window=win, keyboard=kb,
                          seed=int(settings.plan_seed))
        block.add_condition(plans)
        block.on_start(lambda _: tr.send(settings.triggers["block_start"]))
        block.on_end(lambda _: tr.send(settings.triggers["block_end"]))
        block.run_trial(partial(run_trial, stim_bank=bank, trigger_runtime=tr)).to_dict(rows)
        summary = summarize_trials(rows)
        pd.DataFrame(rows).to_csv(settings.res_file, index=False)
        goodbye = bank.get_and_format(
            "good_bye", completed=summary["completed"], mean_mt=fmt(summary["mean_mt"]),
            slope=fmt(summary["slope"]), throughput=fmt(summary["throughput"]),
        )
        StimUnit("good_bye", win, kb, runtime=tr).add_stim(goodbye).wait_and_continue(terminate=True)
        tr.send(settings.triggers["experiment_end"])
        tr.close()
        core.quit()


def main():
    run(parse_task_run_options(task_root=Path(__file__).resolve().parent,
                               description="Run Fitts Law pointing task",
                               default_config_by_mode=DEFAULT_CONFIG_BY_MODE, modes=MODES))


if __name__ == "__main__":
    main()
