from __future__ import annotations
from contextlib import nullcontext
from functools import partial
from pathlib import Path
from typing import Any
import pandas as pd
from psychopy import core
from psyflow import BlockUnit,StimBank,StimUnit,SubInfo,TaskSettings,context_from_config,initialize_exp,initialize_triggers,load_config,parse_task_run_options,runtime_context
from src import generate_trial_plans,run_trial,summarize_trials
MODES=("human","qa","sim"); DEFAULT_CONFIG_BY_MODE={"human":"config/config.yaml","qa":"config/config_qa.yaml","sim":"config/config_scripted_sim.yaml"}
def fmt(v): return "--" if v is None else f"{v:.3f}"
def run(options):
 root=Path(__file__).resolve().parent; cfg=load_config(str(options.config_path)); out=None; scope=nullcontext(); ctx=None
 if options.mode in ("qa","sim"): ctx=context_from_config(task_dir=root,config=cfg,mode=options.mode); out=ctx.output_dir; scope=runtime_context(ctx)
 with scope:
  subject={"subject_id":"qa"} if options.mode=="qa" else ({"subject_id":str(ctx.session.participant_id or "sim")} if options.mode=="sim" else SubInfo(cfg["subform_config"]).collect())
  settings=TaskSettings.from_dict(cfg["task_config"]); settings.add_subinfo(subject)
  if out is not None: settings.save_path=str(out)
  if options.mode=="qa" and out is not None: out.mkdir(parents=True,exist_ok=True); settings.res_file=str(out/"qa_trace.csv"); settings.log_file=str(out/"qa_psychopy.log"); settings.json_file=str(out/"qa_settings.json")
  settings.triggers=cfg["trigger_config"]; tr=initialize_triggers(mock=True) if options.mode in ("qa","sim") else initialize_triggers(cfg); win,kb=initialize_exp(settings); bank=StimBank(win,cfg["stim_config"]).preload_all(); settings.save_to_json(); tr.send(settings.triggers.get("experiment_start")); StimUnit("instruction",win,kb,runtime=tr).add_stim(bank.get("instruction")).wait_and_continue()
  plans=generate_trial_plans(taps_per_condition=int(settings.taps_per_condition),seed=int(settings.plan_seed)); rows=[]; (BlockUnit(block_id="pointing",block_idx=0,settings=settings,window=win,keyboard=kb).add_condition(plans).on_start(lambda _:tr.send(settings.triggers.get("block_start"))).on_end(lambda _:tr.send(settings.triggers.get("block_end"))).run_trial(partial(run_trial,stim_bank=bank,trigger_runtime=tr,block_id="pointing",block_idx=0)).to_dict(rows))
  s=summarize_trials(rows); StimUnit("good_bye",win,kb,runtime=tr).add_stim(bank.get_and_format("good_bye",completed=s["completed"],mean_mt=fmt(s["mean_mt"]),slope=fmt(s["slope"]),throughput=fmt(s["throughput"]))).wait_and_continue(terminate=True); tr.send(settings.triggers.get("experiment_end")); pd.DataFrame(rows).to_csv(settings.res_file,index=False); tr.close(); core.quit()
def main(): run(parse_task_run_options(task_root=Path(__file__).resolve().parent,description="Run Fitts Law pointing task",default_config_by_mode=DEFAULT_CONFIG_BY_MODE,modes=MODES))
if __name__=="__main__": main()

