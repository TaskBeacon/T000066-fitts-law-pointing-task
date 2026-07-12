# Fitts Law Task Logic Audit

## 1. Paradigm Intent
Measure the speed-accuracy relation as movement amplitude increases and target width decreases.

## 2. Block/Trial Workflow
Sixteen randomized A x W sets. Each begins with one unscored homing click followed by eight scored alternating left/right acquisitions.

## 3. Condition Semantics
Amplitude: 6/10/14/18 deg; width: 0.75/1.5/2.25/3 deg. Shannon ID is `log2(A/W+1)`.

## 4. Response and Scoring Rules
Pointer selection inside the active target is a hit; no acquisition within 3 s is timeout. Regress cell mean movement time on ID; throughput is 1/slope.

## 5. Stimulus Layout Plan
One active 6-deg-tall rectangle at x = +/-A/2 and a small fixed center marker.

## 6. Trigger Plan
Target onset 20, hit 30, completed movement 31, timeout 32.

## 7. Architecture Decisions (Auditability)
PsyFlow owns pointer hit-testing, timing, selection triggers, trial identity, and data. Task-local planning preserves within-set alternation.

## 8. Inference Log
Screen degrees replace inches; Shannon ID replaces the original `log2(2A/W)` convention. Discrete acquisitions replace fixed-duration plate tapping so each movement is directly timed.

