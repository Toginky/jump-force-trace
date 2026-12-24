"""python demo.py: two made-up players, same height, different jump."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from jump import analyse, simulate_jump

players = {"Player A": dict(dip=0.45, push=1.75, push_time=0.33), "Player B": dict(dip=0.75, push=1.292, push_time=0.50)}
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), sharey=True)
for ax, (name, kw) in zip(axes, players.items()):
    f = simulate_jump(**kw)
    r = analyse(f)
    m, x, w = r["marks"], np.arange(len(f)) / 1000, 95 * 9.81
    ax.fill_between(x[m["low"]:m["turn"]], w, f[m["low"]:m["turn"]], color="#1456b8", alpha=.35)
    ax.fill_between(x[m["turn"]:m["off"]], w, f[m["turn"]:m["off"]], color="#d43a12", alpha=.35)
    ax.plot(x, f, color="#10241a", lw=1.8)
    ax.set_xlim(0.8, 2.9)
    ax.set_title(f"{name}: {r['height_cm']:.0f} cm, {r['push_ms']:.0f} ms pushing up", loc="left", weight="bold")
    ax.set_xlabel("Seconds")
    ax.spines[["top", "right"]].set_visible(False)
    print(name, {k: round(float(v), 1) for k, v in r.items() if k != "marks"})
axes[0].set_ylabel("Force (N)")
axes[1].text(0.85, 3500, "Blue: braking\nRed: pushing up", size=9)
fig.tight_layout()
fig.savefig("jumps.png", dpi=130)
