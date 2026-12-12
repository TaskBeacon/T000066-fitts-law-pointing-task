# Fitts Law Pointing Task

| Field | Value |
|---|---|
| Name | Fitts Law Pointing Task |
| Version | 0.1.0 with audit corrections |
| Date Updated | 2026-12-13 |
| PsyFlow Version | local runtime with capture_pointer_sequence |
| PsychoPy Version | current local runtime |
| Modality | Behavioral |
| Language | English |

## 1. Task Overview

The participant uses a mouse to acquire alternating targets at 16 combinations of distance and width. The task measures time from target onset to a successful click. Clicks outside the active rectangle allow retries and do not generate individual spatial error records.

## 2. Task Flow

![Task Flow](task_flow.png)

### Block-Level Flow

One block presents 16 shuffled sets of nine targets. Both platforms now shuffle the amplitude-major grid directly with plan seed 66066. Earlier versions transformed the seed differently. Keep historical runs separate by version.

### Trial-Level Flow

The first target is on the left. Targets alternate continuously, including at set boundaries. A target disappears on acquisition or timeout. The first target in each set positions the pointer. Each of the following eight presentations can contribute one movement.

### Controller Logic

The schedule is fixed. After any timeout the next successful acquisition restores the starting position. Only contiguous hits within a set can define a scored reciprocal movement.

## 3. Configuration Summary

### a. Subject Info

Use participant ID 101 through 999. Rows include subject_id, run_mode and schedule_seed. The formal entry rejects QA and simulation profiles.

### b. Window Settings

The default is 1280 × 800, 35.5 cm display width and 50 cm viewing distance. Calibrate the monitor and confirm both target edges are visible.

### c. Stimuli

One teal rectangle, 6° high, appears at ±A/2 around a central marker. Widths are 0.75°, 1.5°, 2.25° and 3°. Amplitudes are 6°, 10°, 14° and 18°.

### d. Timing

The acquisition deadline is 3 s. QA and both simulation profiles use one homing target and one movement per cell with a scaled 0.5 s nominal deadline.

### e. Triggers

Experiment start/end 1/99, block start/end 10/90, target onset 20, hit 30, completion 31, timeout 32. The default driver is mock.

### f. Adaptive Controller

None. A timeout affects scoring only.

## 4. Methods (for academic publication)

This screen adaptation uses discrete acquisitions and nominal Shannon difficulty `log2(A/W + 1)`. The movement_time field preserves the first hit latency in seconds, including homing hits. Use only scored rows for analysis. A timeout has a missing latency. The summary fits an unweighted regression of each available condition's mean movement time against difficulty. At least two distinct difficulty values are required. Throughput is the reciprocal of a positive slope. Missing estimates display as two dashes.

## 5. Run

```shell
python main.py human
python main.py qa --config config/config_qa.yaml
python main.py sim --config config/config_scripted_sim.yaml
python main.py sim --config config/config_sampler_sim.yaml
python -m pytest -q tests
```
