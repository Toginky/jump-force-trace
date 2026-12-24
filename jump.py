"""Read a countermovement jump from its raw force trace."""
import numpy as np

G = 9.81


def simulate_jump(mass=95, dip=0.6, push=1.45, push_time=0.42, hz=1000, noise=4, seed=0):
    """Made-up force (N): stand, dip, push, fly, land."""
    t = lambda s: np.arange(int(s * hz)) / hz
    dip_t, push_t = t(0.3), t(push_time)
    rel = np.concatenate([
        np.ones(hz), 1 - dip * np.sin(np.pi * dip_t / 0.3) ** 2,
        1 + push * np.sin(np.pi * push_t / push_time) ** 0.95, 1 - t(0.03) / 0.03])
    speed = np.sum(rel - 1) * G / hz
    land = t(0.6)
    rel = np.concatenate([rel, np.zeros(int(2 * speed / G * hz)),
                          1 + 3 * np.exp(-((land - 0.06) / 0.045) ** 2) - np.exp(-land / 0.012)])
    return rel * mass * G + np.random.default_rng(seed).normal(0, noise, len(rel))


def analyse(force, hz=1000):
    """Height, take-off speed and phase times from quiet standing to take-off."""
    force = np.asarray(force, float)
    quiet = force[:int(0.8 * hz)]
    weight = quiet.mean()
    mass = weight / G
    start = np.flatnonzero(np.abs(force - weight) > 5 * quiet.std())[0]
    air = np.flatnonzero(force < 0.05 * weight)
    off = air[air > start][0]
    land = off + np.flatnonzero(force[off:] > 0.1 * weight)[0]
    acc = (force - weight) / mass
    v = np.concatenate(([0], np.cumsum((acc[1:] + acc[:-1]) / 2) / hz))
    low = start + np.argmin(v[start:off])           # fastest point on the way down
    turn = low + np.flatnonzero(v[low:off] >= 0)[0]  # bottom of the dip
    flight = (land - off) / hz
    return {
        "height_cm": v[off] ** 2 / (2 * G) * 100,
        "flight_height_cm": G * flight ** 2 / 8 * 100,
        "takeoff_speed": v[off],
        "brake_ms": (turn - low) / hz * 1000,
        "push_ms": (off - turn) / hz * 1000,
        "peak_push_n_per_kg": force[turn:off].max() / mass,
        "marks": {"start": start, "low": low, "turn": turn, "off": off, "land": land},
    }
