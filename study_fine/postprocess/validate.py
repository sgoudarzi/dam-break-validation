#!/usr/bin/env python3
"""
Dam-break-with-obstacle validation post-processing.

Reads the OpenFOAM function-object output for this case and produces three
validation figures:

  1. front_position.png   -- surge-front leading edge:  Z/L vs T* (kinematic)
  2. obstacle_pressure.png-- pressure histories at the four obstacle probes
  3. obstacle_force.png   -- horizontal force F_x on the obstacle vs time

If the reference/*.csv files have been populated with digitized experimental
data, those points are overlaid automatically.

Run from the case root after the solver finishes:
    python3 postprocess/validate.py
"""

import os
import glob
import math

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---- physical constants / scales ----
L   = 0.146     # column width  [m]
H   = 0.292     # column height [m]
G   = 9.81
RHO = 1000.0

HERE = os.path.dirname(os.path.abspath(__file__))
CASE = os.path.dirname(HERE)
PP   = os.path.join(CASE, "postProcessing")
REF  = os.path.join(CASE, "reference")
OUT  = HERE


def _read_ref(name):
    """Read a reference CSV (T_star, value), skipping # comments. Returns (T, v) or None."""
    path = os.path.join(REF, name)
    if not os.path.isfile(path):
        return None
    rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.replace(",", " ").split()
            if len(parts) >= 2:
                try:
                    rows.append((float(parts[0]), float(parts[1])))
                except ValueError:
                    pass
    if len(rows) < 2:        # only the anchor / nothing usable
        return None
    arr = np.array(sorted(rows))
    return arr[:, 0], arr[:, 1]


# ----------------------------------------------------------------------------
# 1. Surge-front position
# ----------------------------------------------------------------------------
def front_position():
    base = os.path.join(PP, "frontTracking")
    files = glob.glob(os.path.join(base, "*", "floorLine_*.xy"))
    if not files:
        print("[front] no frontTracking output found, skipping.")
        return

    pts = []
    for fp in files:
        t = float(os.path.basename(os.path.dirname(fp)))
        data = np.loadtxt(fp)
        if data.ndim == 1:
            data = data[None, :]
        x, a = data[:, 0], data[:, 1]
        wet = np.where(a >= 0.5)[0]          # cells flagged as water
        xf = x[wet].max() if wet.size else 0.0
        pts.append((t, xf))

    pts = np.array(sorted(pts))
    t, xf = pts[:, 0], pts[:, 1]
    Tstar = t * math.sqrt(2 * G / L)
    Zol   = xf / L

    plt.figure(figsize=(7, 5))
    plt.plot(Tstar, Zol, "-", lw=2, label="OpenFOAM (interFoam)")
    ref = _read_ref("koshizuka_oka_1996_front.csv")
    if ref:
        plt.plot(ref[0], ref[1], "ks", ms=6, label="Koshizuka & Oka (1996)")
    else:
        print("[front] no usable K&O reference data yet -- plotting sim only.")
    plt.axhline(4.0, color="0.7", ls="--", lw=1)   # opposite wall at x=4L
    plt.xlabel(r"$T^* = t\,\sqrt{2g/L}$")
    plt.ylabel(r"$Z/L = x_\mathrm{front}/L$")
    plt.title("Surge-front leading edge")
    plt.grid(alpha=0.3); plt.legend()
    out = os.path.join(OUT, "front_position.png")
    plt.tight_layout(); plt.savefig(out, dpi=150)
    print(f"[front] wrote {out}")


# ----------------------------------------------------------------------------
# 2. Obstacle pressure probes
# ----------------------------------------------------------------------------
def obstacle_pressure():
    pfile = glob.glob(os.path.join(PP, "pressureProbes", "*", "p"))
    if not pfile:
        print("[pressure] no probe output found, skipping.")
        return
    pfile = sorted(pfile)[0]
    data = np.loadtxt(pfile, comments="#")
    t = data[:, 0]
    p = data[:, 1:]                      # 4 probe columns
    heights = [4, 12, 24, 40]            # mm above floor

    plt.figure(figsize=(7, 5))
    for i in range(p.shape[1]):
        plt.plot(t, p[:, i] / 1000.0, lw=1.5, label=f"y = {heights[i]} mm")
    plt.xlabel("t [s]")
    plt.ylabel("p [kPa]")
    plt.title("Impact pressure on obstacle upstream face")
    plt.grid(alpha=0.3); plt.legend()
    out = os.path.join(OUT, "obstacle_pressure.png")
    plt.tight_layout(); plt.savefig(out, dpi=150)
    print(f"[pressure] wrote {out}")

    # also report the non-dimensional peak for the lowest probe
    peak = p[:, 0].max()
    print(f"[pressure] peak at y=4mm: {peak/1000:.2f} kPa  "
          f"(P* = p/(rho g H) = {peak/(RHO*G*H):.2f})")


# ----------------------------------------------------------------------------
# 3. Obstacle force
# ----------------------------------------------------------------------------
def obstacle_force():
    ffile = glob.glob(os.path.join(PP, "obstacleForces", "*", "force*.dat"))
    if not ffile:
        print("[force] no forces output found, skipping.")
        return
    ffile = sorted(ffile)[0]

    t, fx = [], []
    with open(ffile) as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            toks = line.replace("(", " ").replace(")", " ").split()
            try:
                vals = [float(x) for x in toks]
            except ValueError:
                continue
            # layout: time  total(x y z)  pressure(x y z)  viscous(x y z) ...
            t.append(vals[0])
            fx.append(vals[1])
    t, fx = np.array(t), np.array(fx)

    plt.figure(figsize=(7, 5))
    plt.plot(t, fx, "-", lw=2)
    plt.xlabel("t [s]")
    plt.ylabel(r"$F_x$ on obstacle [N]")
    plt.title("Horizontal load on obstacle")
    plt.grid(alpha=0.3)
    out = os.path.join(OUT, "obstacle_force.png")
    plt.tight_layout(); plt.savefig(out, dpi=150)
    print(f"[force] wrote {out}")
    if fx.size:
        print(f"[force] peak F_x = {fx.max():.2f} N  at t = {t[np.argmax(fx)]:.3f} s")


if __name__ == "__main__":
    front_position()
    obstacle_pressure()
    obstacle_force()
    print("done.")
