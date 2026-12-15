"""Parametric tissue surfaces, in local anatomical coordinates."""

from functools import lru_cache
from math import cos, pi, sin

import numpy as np
import optics as gl
from optics import rot

V = np.array
ink = "493578"
navy = "32325f"
purple = "9264b3"
pink = "e990aa"
coral = "e26768"
teal = "4cb6ac"
cyan = "86ddca"
gold = "ffb728"
bone = "f4c8ac"


def rgb(c):
    return V(list(bytes.fromhex(c))) / 255 if isinstance(c, str) else V(c)


def unit(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-10)


def power(x, e):
    return np.sign(x) * abs(x) ** e


def grid(x, y, z):
    return np.stack(np.broadcast_arrays(x, y, z), axis=-1)


class Shape:
    def __init__(self):
        self.v = []
        self.f = []
        self.n = 0

    def surface(self, p, c):
        n, m = p.shape[:2]
        d = np.roll(p, -1, 1) - np.roll(p, 1, 1)
        norm = unit(np.cross(d, np.gradient(p, axis=0)))
        norm[0] = norm[1]
        norm[-1] = norm[-2]
        i = np.arange(n * m).reshape(n, m)[:-1]
        j = np.roll(i, -1, axis=1)
        self.f.append(
            (np.stack([i, j, i + m, j, j + m, i + m], axis=-1) + self.n).ravel()
        )
        self.v.append(
            np.concatenate([p, norm, np.broadcast_to(rgb(c), p.shape)], axis=2).reshape(
                -1, 9
            )
        )
        self.n += m * n

    def oval(self, pos, r, c, e=1, R=None, n=24, disc=False):
        a = np.linspace(-pi / 2 + 0.0001, pi / 2 - 0.0001, n // 2 + 1)[:, None]
        b = np.arange(n) * 2 * pi / n
        u = power(np.cos(a), e)
        v = power(np.sin(a), e)
        if disc:
            v *= 0.36 + 1.75 * u * u
        p = grid(u * power(np.cos(b), e), v, u * power(np.sin(b), e)) * V(r)
        if R is not None:
            p = p @ R.T
        self.surface(p + pos, c)

    def tube(self, path, r, c, n=10):
        path = V(path)
        tangent = unit(np.gradient(path, axis=0))
        up = np.eye(3)[np.argmin(np.max(abs(tangent), axis=0))]
        right = unit(np.cross(tangent, up))
        top = np.cross(tangent, right)
        a = np.arange(n) * 2 * pi / n
        frame = (
            right[:, None, :] * np.cos(a)[None, :, None]
            + top[:, None, :] * np.sin(a)[None, :, None]
        )
        self.surface(
            path[:, None, :] + np.broadcast_to(r, (len(path),))[:, None, None] * frame,
            c,
        )

    def build(self):
        return gl.Object(np.vstack(self.v), np.concatenate(self.f))


def nuc(g, p, r, R=None):
    g.oval(p, r, ink, R=R, n=20)
    g.oval(V(p) + V(r) * [0.15, 0.18, 0.85], min(r) * 0.34, "ac80c6", n=12)


def sheet(g, kind):
    rng = np.random.default_rng(4)
    flat = kind == "air"
    deep = kind == "throat"
    w = 1.46 if flat else 0.87
    rows = 3 if flat else 4
    cols = 5 if flat else 8
    heights = [0.8, 0.68, 0.55, 0.4, 0.28] if deep else [0.26] if flat else [2.32]
    y = -sum(heights) / 2
    g.oval((0, y - 0.10, 0), (3.76, 0.10, 1.88), "448e94", 0.16, n=40)
    g.oval((0, y - 0.34, 0), (3.77, 0.165, 1.90), "b0dcd6", 0.20, n=40)
    for h in heights:
        for k in range(rows):
            for i in range(cols):
                x = (i - (cols - 1) / 2) * w
                z = (k - (rows - 1) / 2) * 3.55 / rows
                c = rgb(rng.choice(["f19a9d", "ed8f94", "f7a397", "ee939f", "ef9aab"]))
                if flat:
                    c = rgb(rng.choice(["e697af", "eea3ab", "ef92a2"]))
                g.oval(
                    (x, y + h / 2, z), (w * 0.502, h * 0.507, 1.8 / rows), c, 0.31, n=24
                )
                if flat or (deep and h == heights[-1]):
                    nuc(g, (x, y + h - 0.012, z), (0.28, 0.083, 0.205))
                elif k == rows - 1:
                    nuc(
                        g,
                        (
                            x,
                            y
                            + h * (0.34 if not deep else 0.5)
                            + rng.uniform(-0.038, 0.038),
                            z + 1.70 / rows,
                        ),
                        (0.194, min(0.35, h * 0.32), 0.099),
                    )
                if not deep and not flat:
                    for j in range(5):
                        for l in range(5):
                            g.oval(
                                (
                                    x + (j - 2) * 0.158,
                                    y + h + 0.055,
                                    z + (l - 2) * 0.155,
                                ),
                                (0.046, rng.uniform(0.165, 0.235), 0.046),
                                "b84e68" if k == 3 else "cd6176",
                                0.73,
                                n=8,
                            )
                    if i < cols - 1:
                        g.oval(
                            (x + w / 2, y + h - 0.21, z),
                            (0.051, 0.065, 0.46),
                            "653761",
                            0.4,
                            n=12,
                        )
        y += h


def net(g):
    rng = np.random.default_rng(67)
    for i in range(64):
        a = rng.uniform(-1.25, 1.25)
        x = np.linspace(-3.65, 3.65, 46)
        y = 1.72 * np.sin(a * x * 0.36 + rng.uniform(-pi, pi)) + 0.12 * np.sin(
            x * 3 + i
        )
        z = 0.94 * np.sin(x * 0.67 + i * 4)
        g.tube(
            grid(x, y, z),
            rng.uniform(0.02, 0.066),
            rng.choice(["ba7696", "e48b90", "f2ad92", "cd6583", "6c81a8", "51899c"]),
            8,
        )
    for i in range(10):
        p = V([rng.uniform(-3, 3), rng.uniform(-1.45, 1.45), rng.uniform(-0.6, 1)])
        m = rot(z=rng.uniform(-1, 1))
        g.oval(p, (0.8, 0.225, 0.204), teal, R=m)
        nuc(g, p + [0, 0, 0.16], (0.29, 0.128, 0.09), m)


def neuron(g):
    rng = np.random.default_rng(47)
    soma = V([-1.83, 0, 0])
    g.oval(soma, (0.91, 0.84, 0.63), "997acb", n=60)
    nuc(g, soma + [0, 0, 0.50], (0.43, 0.40, 0.22))

    def tree(p, a, length, width, level):
        u = np.linspace(0, 1, 14)
        t = a + rng.uniform(-0.36, 0.36) * u + 0.13 * np.sin(u * 7)
        path = p + grid(
            length * u * np.cos(t), length * u * np.sin(t), u * rng.uniform(-0.37, 0.37)
        )
        g.tube(path, width * (1 - 0.61 * u), "8566b2", 12)
        if level:
            for sign in (-1, 1):
                tree(
                    path[-1],
                    t[-1] + sign * rng.uniform(0.23, 0.8),
                    length * 0.57,
                    width * 0.53,
                    level - 1,
                )
        else:
            g.oval(path[-1], 0.048, "9a65ad", n=10)

    for a in np.linspace(0.91, 2 * pi - 0.9, 8):
        tree(soma + 0.50 * V([cos(a), sin(a), 0]), a, 0.93, 0.24, 3)
    g.oval((-0.87, 0, 0), (0.75, 0.24, 0.24), "8666b1")
    g.tube([[-1, 0, 0], [3.22, 0, 0]], 0.101, "7455a1", 24)
    for x in np.arange(-0.22, 3, 0.85):
        g.oval((x, 0, 0), (0.365, 0.223, 0.223), cyan, 0.5, n=32)
        for dx in [-0.25, -0.2, 0.2, 0.25]:
            g.oval((x + dx, 0, 0), (0.026, 0.222, 0.222), "54abac", n=20)
    for a in [-1, -0.52, 0.05, 0.51, 1.05]:
        u = np.linspace(0, 1, 14)
        end = V([4.13 - 0.41 * a * a, a, 0.21])
        g.tube(grid(3.12 + (end[0] - 3.12) * u, a * u**1.4, 0.21 * u), 0.05, "8056a4")
        g.oval(end, (0.12, 0.085, 0.093), "ab67a2")
        g.oval(end + [0.39, 0, 0], (0.091, 0.22, 0.16), pink)
    for x, y in [(0.65, 0.91), (2.38, -0.96)]:
        p = V([x, y, -0.19])
        g.oval(p, (0.30, 0.24, 0.24), teal)
        nuc(g, p + [0, 0, 0.13], (0.158, 0.135, 0.12))
        for a in np.linspace(0, 2 * pi, 10, endpoint=False):
            g.tube(
                [
                    p,
                    p + [0.38 * cos(a), 0.34 * sin(a), -0.1],
                    p + [0.68 * cos(a + 0.32), 0.67 * sin(a + 0.32), 0],
                ],
                [0.095, 0.052, 0.009],
                teal,
            )
        g.tube([p, [x, y * 0.46, 0], [x, 0, 0]], 0.06, teal)


def muscle(g, cardiac):
    def fiber(start, end, r, seed):
        start, end = V(start), V(end)
        u = np.linspace(0, 1, 180)
        path = start + u[:, None] * (end - start)
        length = np.linalg.norm(end - start)
        b = u * length
        c = (1 + 0.13 * np.cos(b * 33) + 0.052 * np.cos(b * 66))[:, None, None] * rgb(
            "dc737d" if cardiac else "e4878d"
        )
        g.tube(path, r, c, 48)
        for a in np.linspace(0, 2 * pi, 16, endpoint=False):
            if abs(start[1] - end[1]) < 0.01:
                g.tube(path[::6] + V([0, r * cos(a), r * sin(a)]), 0.009, "c57278", 5)
        if cardiac:
            for k in np.arange(0.22, 1, 0.49):
                nuc(
                    g,
                    start + (end - start) * k + [0, 0, r * 0.88],
                    (0.25, 0.126, 0.081),
                )
            for k in np.arange(0.45, 0.94, 0.49):
                g.tube(
                    [start + (end - start) * (k + j / length) for j in [-0.037, 0.037]],
                    r + 0.009,
                    "71354c",
                    32,
                )
        else:
            for k in [0.1, 0.37, 0.74, 0.9]:
                nuc(
                    g,
                    start
                    + (end - start) * (k + 0.045 * sin(seed + k * 77))
                    + [0, r * 0.68, r * 0.67],
                    (0.252, 0.082, 0.081),
                )
        for p in [start, end]:
            g.oval(p, (0.034, r, r), "cb6774", n=28)
            for a in np.linspace(0, 2 * pi, 11, endpoint=False):
                g.oval(
                    p + V([0.03, 0.7 * r * cos(a), 0.7 * r * sin(a)]),
                    0.045,
                    "f4aa91",
                    n=8,
                )

    if cardiac:
        for y in [-1.48, 0, 1.48]:
            fiber((-3.72, y, 0), (3.72, y, 0), 0.345, 4)
        for x, y, d in [
            (-3, -1.48, 1),
            (-0.28, 0, -1),
            (-1.84, 0, 1),
            (1.09, 1.48, -1),
        ]:
            fiber((x, y, 0), (x + 1.95, y + d * 1.48, 0), 0.289, 3)
    else:
        for k in range(2):
            for j in range(4):
                y = (j - 1.5) * 0.94 + 0.33 * k
                fiber((-3.68, y, -k * 0.83), (3.68, y, -k * 0.83), 0.457, j)


@lru_cache(None)
def model(key):
    g = Shape()
    if key in ["gut", "air", "throat"]:
        sheet(g, key)
    if key == "net":
        net(g)
    if key == "neuron":
        neuron(g)
    if key in ["skeletal", "cardiac"]:
        muscle(g, key == "cardiac")
    if key == "rbc":
        g.oval((0, 0, 0), (0.47, 0.18, 0.47), "d13642", n=40, disc=True)
    if key == "leuko":
        g.oval((0, 0, 0), (0.53, 0.50, 0.5), "c2b0e3", n=40)
        for i in range(3):
            g.oval(
                (0.195 * cos(i * 2), 0.195 * sin(i * 2), 0.36),
                (0.175, 0.18, 0.18),
                "704183",
            )
    if key == "flake":
        g.oval((0, 0, 0), (0.42, 0.091, 0.35), pink, n=20)
        nuc(g, (0, 0.066, 0), (0.18, 0.05, 0.14))
    if key == "spindle":
        t = np.linspace(-1, 1, 54)
        g.tube(grid(t * 1.76, 0, 0), 0.278 * (1 - t * t) ** 1.32, "e67a7b", 32)
        nuc(g, (0, 0, 0.226), (0.39, 0.093, 0.082))
    return g.build()
