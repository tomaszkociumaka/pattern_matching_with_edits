#!/usr/bin/env python3
"""Compute the polyline of the potential Phi drawn in potential.tex.

Toy values chosen for readability: K=2, g=1.6, B=0.25, rho_0=3, D^2=3, d-1=K-g.
Phi(z) = min(z + D^2(d-1) + 2B, max(z - 2B, Phi_0(z))), where Phi_0 equals rho_0 + tK on
[rho_t - B, rho_t + B] and interpolates linearly in between (Lemma "Length of the change").
"""
import math

K, g, B, R0, DD = 2.0, 1.6, 0.25, 3.0, 3
DM1 = K - g


def rho(t):
    return R0 + t * g


def phi0(z):
    t = math.floor((z - (R0 - B)) / g)
    if z <= rho(t) + B:
        return R0 + t * K
    x0, x1 = rho(t) + B, rho(t + 1) - B
    return R0 + t * K + K * (z - x0) / (x1 - x0)


def phi(z):
    return min(z + DD * DM1 + 2 * B, max(z - 2 * B, phi0(z)))


def corners(lo=0.0, hi=11.0, steps=2200):
    pts = [(lo + (hi - lo) * i / steps, 0.0) for i in range(steps + 1)]
    pts = [(z, phi(z)) for z, _ in pts]
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = out[-1], pts[i], pts[i + 1]
        if abs((y1 - y0) / (x1 - x0) - (y2 - y1) / (x2 - x1)) > 1e-6:
            out.append(pts[i])
    out.append(pts[-1])
    return out


if __name__ == "__main__":
    print(" -- ".join(f"({x:.3f},{y:.3f})" for x, y in corners()))
    for t in range(DD + 1):
        assert abs(phi(rho(t)) - (R0 + t * K)) < 1e-9
