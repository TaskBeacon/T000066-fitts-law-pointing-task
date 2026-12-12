import math

import pytest

from src.utils import generate_trial_plans, summarize_trials


def session(taps=8):
    return generate_trial_plans(taps_per_condition=taps, seed=66066)


def test_reciprocal_geometry_and_shared_order():
    rows = [p.to_dict() for p in session()]
    assert len(rows) == 144
    assert " ".join(r["condition"] for r in rows if r["is_homing"]) == (
        "a6_w3 a14_w1.5 a10_w1.5 a18_w3 a18_w0.75 a6_w0.75 a14_w2.25 a10_w0.75 "
        "a6_w2.25 a14_w3 a18_w2.25 a14_w0.75 a6_w1.5 a18_w1.5 a10_w2.25 a10_w3"
    )
    for i, r in enumerate(rows):
        assert r["tap_index"] == i % 9
        assert r["active_side"] == ("left" if i % 2 == 0 else "right")
        assert r["target_x_deg"] == (-1)**(i+1) * r["amplitude_deg"] / 2
        assert r["index_of_difficulty"] == pytest.approx(math.log2(1 + r["amplitude_deg"] / r["target_width_deg"]))
        if i % 9:
            assert r["condition"] == rows[i-1]["condition"]
            assert abs(r["target_x_deg"] - rows[i-1]["target_x_deg"]) == r["amplitude_deg"]


def test_missed_homing_and_reacquisition_are_excluded():
    rows = [dict(p.to_dict(), completed=i not in (0, 3), movement_time=None if i in (0, 3) else 0.5)
            for i, p in enumerate(session()[:6])]
    summary = summarize_trials(rows)
    assert [r["scored"] for r in rows] == [False, False, True, False, False, True]
    assert summary["completed"] == 2
    assert summary["slope"] is summary["throughput"] is None


def test_fit_uses_condition_means_and_excludes_missing_times():
    rows = [dict(p.to_dict(), completed=True, movement_time=0.1 + 0.2*p.to_dict()["index_of_difficulty"])
            for p in session()]
    rows[1]["movement_time"] = None
    rows[4]["movement_time"] += 0.1
    rows[5]["movement_time"] -= 0.1
    result = summarize_trials(rows)
    assert result["completed"] == 127
    assert result["slope"] == pytest.approx(0.2)
    assert result["intercept"] == pytest.approx(0.1)
    assert result["throughput"] == pytest.approx(5)


def test_no_usable_movements():
    rows = [dict(p.to_dict(), completed=False, movement_time=None) for p in session(1)]
    assert len(rows) == 32
    result = summarize_trials(rows)
    assert result["completed"] == 0
    assert result["mean_mt"] is result["throughput"] is result["slope"] is None


def test_invalid_plan():
    with pytest.raises(ValueError):
        generate_trial_plans(taps_per_condition=0, seed=1)
    with pytest.raises(ValueError):
        generate_trial_plans(taps_per_condition=1, seed=2**32)
