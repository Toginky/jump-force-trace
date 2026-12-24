import numpy as np

from jump import analyse, simulate_jump


def test_impulse_and_flight_time_agree():
    r = analyse(simulate_jump())
    assert abs(r["height_cm"] - r["flight_height_cm"]) < 1.5


def test_bigger_push_jumps_higher():
    assert analyse(simulate_jump(push=1.6))["height_cm"] > analyse(simulate_jump(push=1.3))["height_cm"]


def test_phases_are_in_order():
    m = analyse(simulate_jump())["marks"]
    assert list(m.values()) == sorted(m.values())
