# Fitts Law Task Logic Audit

## 1. Paradigm Intent
Measure the speed-accuracy relation as movement amplitude increases and target width decreases.

## 2. Block/Trial Workflow
Sixteen randomized A x W sets. Each begins with one unscored homing target followed by eight potential scored acquisitions. Left and right alternate continuously across set boundaries.

## 3. Condition Semantics
Amplitude: 6/10/14/18 deg; width: 0.75/1.5/2.25/3 deg. Shannon ID is `log2(A/W+1)`.

## 4. Response and Scoring Rules
Pointer selection inside the active target is a hit. No acquisition within 3 s is a timeout. Only consecutive hits within the same set define a reciprocal movement. Regress cell mean movement time on ID when at least two distinct IDs are available. Throughput is 1/slope for positive slopes.

## 5. Stimulus Layout Plan
One active 6-deg-tall rectangle at x = +/-A/2 and a small fixed center marker.

## 6. Trigger Plan
Target onset 20, hit 30, completed movement 31, timeout 32.

## 7. Architecture Decisions (Auditability)
PsyFlow owns pointer hit-testing, timing, selection triggers, trial identity, and data. Task-local planning preserves within-set alternation.

## 8. Inference Log
Screen degrees replace inches. Shannon ID replaces the original `log2(2A/W)` convention. Discrete acquisitions replace fixed-duration plate tapping so each movement is directly timed. Continuous alternation across sets and excluding the first hit after a timeout are inferred safeguards against ambiguous starting positions.

