"""Render the animated histology atlas with ModernGL and encode in FFmpeg."""

import json
import os
import subprocess
import sys
import time
from functools import lru_cache
from math import cos, pi, sin
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from geometry import Shape, gl, gold, grid, model, nuc, rgb, rot
from PIL import Image, ImageDraw, ImageFont, ImageOps
from script import lessons

os.chdir(Path(__file__).parent)
sc = json.loads(Path("cache/scenes.json").read_text())
W, H = 1920, 1080
gl.init(W, H)
fps = 24
from specimens import photos

blue = "#003768"
red = "#b30838"
sea = "#09665f"


@lru_cache(None)
def font(n, b=True):
    return ImageFont.truetype(
        "C:/Windows/Fonts/" + ("segoeuib" if b else "segoeui") + ".ttf", n
    )


@lru_cache(1)
def card(k, j):
    im = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(im)

    def text(x, y, s, size, col=blue, b=True, anchor="lm", limit=1810):
        while font(size, b).getlength(s) > limit:
            size -= 1
        d.text((x, y), s, col, font(size, b), anchor=anchor)

    if k == 12:
        im.paste("#fafcfb", (0, 0, W, H))
        logo = ImageOps.contain(
            Image.open("../app/assets/lsc-north-harris.png").convert("RGBA"), (370, 230)
        )
        im.alpha_composite(logo, (960 - logo.width // 2, 118))
        portrait = ImageOps.fit(
            Image.open("../app/assets/author-victor-garcia.png"), (161, 161)
        )
        mask = Image.new("L", (161, 161))
        ImageDraw.Draw(mask).ellipse((0, 0, 160, 160), 255)
        d.ellipse((290, 475, 465, 650), "#c7eafb")
        im.paste(portrait, (297, 482), mask)
        text(525, 432, "CREATED BY", 30, red)
        text(525, 509, "Dr. Victor Garcia Martinez, MSN-FNP, RN", 54, limit=1240)
        text(525, 587, "Associate Professor", 44, blue, False)
        text(525, 653, "Lone Star College-North Harris", 44, blue, False)
        text(
            960,
            884,
            "BIOL 2401     /     Chapter 5     /     Narrated with Kokoro af_heart",
            33,
            sea,
            True,
            "mm",
        )
        gl.overlay.write(im.tobytes())
        return
    name, site, idx, pairs = lessons[k]
    category = (
        ["HISTOLOGY"]
        + ["EPITHELIAL TISSUE"] * 3
        + ["CONNECTIVE TISSUE"] * 3
        + ["MUSCLE TISSUE"] * 3
        + ["NERVOUS TISSUE", "HISTOLOGY"]
    )
    text(86, 68, "BIOL 2401    /    CHAPTER 5     •     " + category[k], 29, red)
    text(82, 153, name if k else "Tissues", 78)
    text(1831, 88, f"{k + 1:02}    /    12", 37, blue, True, "rm")
    d.line((85, 226, 1835, 226), "#abc7cf", 2)
    if idx is not None:
        text(1320, 304, "MICROGRAPH", 29, sea)
        text(1320, 368, site, 43, limit=515)
        a = Image.open(photos[idx]).convert("RGB")
        if idx == 8:
            panel = Image.new("RGB", (515, 393), "#f9f8fb")
            a = ImageOps.contain(a, (515, 393))
            panel.paste(a, ((515 - a.width) // 2, 0))
            a = panel
        a = ImageOps.fit(a, (515, 393), method=Image.Resampling.LANCZOS)
        mask = Image.new("L", a.size)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, 514, 392), 22, 255)
        im.paste(a, (1320, 426), mask)
        text(
            1320,
            863,
            [
                "",
                "Tall cells lining a space",
                "Thin walls around air spaces",
                "Many layers of cells",
                "A loose web of fibers",
                "Wavy collagen bundles",
                "Cells in a fluid matrix",
                "Fine transverse bands",
                "Branching muscle cells",
                "Elongated central nuclei",
                "Cells with long processes",
            ][k],
            34,
            blue,
            False,
            limit=515,
        )
    else:
        text(1303, 315, "SMALL INTESTINE", 32, sea)
        for n, (a, b, c) in enumerate(
            [
                ("Epithelial", "Absorbs nutrients", "e78590"),
                ("Connective", "Supports the lining", "338577"),
                ("Muscle", "Moves contents", "bc4852"),
                ("Nervous", "Coordinates activity", "76569f"),
            ]
        ):
            y = 415 + n * 121
            d.rounded_rectangle((1304, y - 20, 1316, y + 58), 6, "#" + c)
            text(1345, y, a, 43)
            text(1345, y + 49, b, 33, blue, False)
    x = 85
    for n in range(len(pairs)):
        d.rounded_rectangle((x, 931, x + 49, 939), 4, red if n <= j else "#a1bac4")
        x += 62
    text(
        84,
        994,
        pairs[j][1]
        if k
        else [
            "Structure, location and function",
            "One organ, several jobs",
            pairs[2][1],
        ][j],
        47,
    )
    gl.overlay.write(im.tobytes())


@lru_cache(65)
def tendon(step):
    g = Shape()
    pull = step / 64
    x = np.linspace(-3.47, 3.47, 120)
    for i in range(12):
        y = (
            (i - 5.5) * 0.289
            + (0.145 - 0.129 * pull) * np.sin(x * 3 + i * 0.35)
            + 0.025 * np.sin(x * 7 + i)
        )
        for j in range(5):
            z = 0.081 * np.sin(x * 3 + j * 1.257)
            c = ["e8a190", "e59992", "d38387", "efb391", "cf7c83"][j]
            g.tube(grid(x, y + 0.083 * np.cos(x * 3 + j * 1.257), z), 0.063, c, 8)
        if i % 2:
            for a in [16 + i, 70 + i * 3]:
                nuc(
                    g,
                    (x[a], y[a] - 0.13, 0.114),
                    (0.31, 0.061, 0.074),
                    rot(z=0.25 * (1 - pull) * cos(x[a] * 3 + i * 0.35)),
                )
    return g.build()


def frame(t):
    k = next((i for i, c in enumerate(sc) if t < c["end"]), len(sc))
    gl.begin()
    if k == 12:
        card(k, 0)
        return gl.end(fade=min(1, (t - sc[-1]["end"]) * 3.5))
    ch = sc[k]
    sec = t - ch["start"]
    span = ch["end"] - ch["start"]
    u = sec / span
    j = sum(a <= t for a, _, _ in ch["lines"][1:])
    dt = t - ch["lines"][j][0]
    card(k, j)
    R = rot(-0.28 + 0.42 * u, 0.24 + 0.12 * sin(sec * 0.28), -0.028 + 0.04 * u)
    size = [0.827, 0.943, 1, 0.896, 0.95, 1, 0.944, 0.848, 1, 1, 0.969, 0.827][k] * (
        1 + 0.046 * sin(pi * u)
    )

    def put(key, p=(0, 0, 0), s=1, r=None, stretch=(1, 1, 1)):
        model(key).draw(R @ p * size, s * size, R if r is None else R @ r, stretch)

    dots = []

    def dot(p, r=0.068, c=gold, glow=0.16):
        dots.append([*(R @ p * size), r * size, *rgb(c), glow])

    def wave(a):
        return 0.5 - 0.5 * cos(a * 2 * pi)

    if k in (0, 11):
        R = rot(-0.29 + 0.37 * u, 0.23 + 0.08 * sin(0.24 * sec))
        off = 0.22 * wave(0.105 * sec)
        put("gut", (0, 1.45 + off, 0), 0.85, stretch=(1, 0.63, 1))
        put("net", (0, 0.07, 0), 0.85, stretch=(1, 0.41, 1.12))
        for y in range(3):
            for x in [-1, 1]:
                for z in [-0.85, 0, 0.85]:
                    h = wave(0.43 * sec - y * 0.17 + x * 0.14)
                    put(
                        "spindle",
                        (x * 1.56, -0.93 - y * 0.47 - off, z),
                        0.91,
                        stretch=(1 - h * 0.22, 1 + h * 0.16, 1),
                    )
        put("neuron", (0, -1.42 - off, 1.35), 0.73, stretch=(1, 0.55, 1))
        dot(((sec * 0.38 % 1 * 5 - 1.5) * 0.73, -1.42 - off, 1.59), 0.092)
        for i in range(13):
            a = (sec * 0.31 + 0.19 * i) % 1
            dot(
                ((i % 7 - 3) * 0.74, 2.49 - a * 2.18 + off, 0.55 + 0.9 * a),
                0.058,
                "ffae15",
            )
    if k == 1:
        R = rot(-0.31 + 0.56 * u, 0.12 + 0.16 * wave(u), -0.034)
        put("gut")
        for i in range(24):
            a = (i * 0.219 + sec * 0.30) % 1
            x = ((i % 8) - 3.5) * 0.87 + 0.1 * sin(i + sec)
            dot((x, 2.38 - a * (3.75 if j >= 3 else 1.03), 1.35 + 0.52 * a), 0.076)
    if k == 2:
        R = rot(-0.26 + 0.49 * u, 0.49 + 0.19 * cos(u * 6))
        put("air")
        for i in range(42):
            a = (i * 0.19 + sec * 0.29) % 1
            x = 3.48 * sin(i * 18.2) + 0.09 * sin(i + sec)
            y = 1.65 - a * 3.22
            z = 1.42 * cos(3 * i)
            for dx in [0, 0.089]:
                dot((x + dx, y, z), 0.073, "1975c2", 0)
    if k == 3:
        put("throat")
        if j == 2:
            for i in range(3):
                v = (dt * 0.28 + i * 0.32) % 1
                put(
                    "flake",
                    (-2 + 4 * v, 1.58 + 0.65 * v, 1.1 - i * 0.9),
                    0.93,
                    rot(z=v * 0.56),
                )
    if k == 4:
        R = rot(-0.23 + 0.44 * u, 0.115, 0.06)
        put("net")
        for i in range(33):
            a = (sec * 0.16 + 0.19 * i) % 1
            dot(
                (
                    3.36 * sin(i * 1.73) + 0.19 * sin(sec + i),
                    2.24 - 4.45 * a,
                    0.92 * cos(i * 2.4),
                ),
                0.058,
            )
    if k == 5:
        pull = wave(sec * 0.25) if j else 0
        R = rot(-0.13 + 0.21 * u, 0.095, 0.128)
        tendon(round(pull * 64)).draw(
            (0, 0, 0), 1, R, (1 + 0.16 * pull, 1 - 0.054 * pull, 1)
        )
    if k == 6:
        R = rot(0.025, 0.11, 0.056)
        for i in range(41):
            a = ((i // 6 + (i % 6) * 0.51 + 0.11 * sin(i * 23)) / 7 + sec * 0.14) % 1
            p = (
                -4.23 + a * 8.46,
                (i % 3 - 1) * 1.41
                + 0.36 * sin(i * 14)
                + 0.16 * cos(sec + i)
                + 0.29 * cos(i % 6),
                (-0.95 if i % 6 < 3 else 0.95) + 0.26 * sin(i),
            )
            put(
                "leuko" if i == 8 else "rbc",
                p,
                min(1, a * 14, (1 - a) * 14) * 0.9,
                rot(i + sec * 0.64, i + 0.41 * sec, i * 1.68),
            )
        for i in range(42):
            dot(
                (
                    ((i * 0.1331 + 0.14 * sec) % 1 - 0.5) * 8,
                    1.9 * sin(i * 6.81),
                    1.55 * cos(i),
                ),
                0.038,
            )
    if k in [7, 8]:
        a = wave(sec * (0.44 if k == 7 else 0.82))
        if k == 7:
            a *= min(1, max(0, dt)) if j == 2 else 0.08
        else:
            a = a**2 * 0.65
        R = rot(-0.35 + 0.26 * u, 0.17, 0.096)
        put(
            ["skeletal", "cardiac"][k - 7],
            stretch=(1 - 0.20 * a, 1 + 0.075 * a, 1 + 0.09 * a),
        )
        if k == 8 and j == 2:
            for y in [-1.48, 0, 1.48]:
                dot(
                    (
                        ((sec * 0.82) % 1 - 0.5) * 7.26 * (1 - 0.20 * a),
                        y * (1 + 0.075 * a),
                        0.4,
                    ),
                    0.078,
                )
    if k == 9:
        R = rot(-0.20 + 0.35 * u, 0.12, 0.14)
        for i in range(7):
            for x in [-1, 1]:
                a = (
                    wave(sec * 0.38 - i * 0.12 - 0.07 * x) ** 2
                    if j == 2
                    else 0.04 * wave(sec * 0.5)
                )
                put(
                    "spindle",
                    (1.80 * x + 0.35 * sin(i * 3.75), (i - 3) * 0.529, 0.1 * cos(i)),
                    stretch=(1 - 0.31 * a, 1 + 0.26 * a, 1 + 0.18 * a),
                )
    if k == 10:
        R = rot(-0.19 + 0.36 * u, 0.09 * sin(0.23 * sec))
        put("neuron")
        a = sec * 0.337 % 1
        if j in [0, 1]:
            for ang in np.linspace(0.91, 2 * pi - 0.9, 8):
                dot(
                    (
                        -1.83 + cos(ang) * (1.31 - 1.02 * a),
                        sin(ang) * (1.31 - 1.02 * a),
                        0.32 + 0.39 * a,
                    ),
                    0.067,
                )
        if j >= 2:
            if a <= 0.8:
                dot((-1.15 + 4.32 * a / 0.8, 0, 0.275), 0.108)
            for b in [-1, -0.52, 0.05, 0.51, 1.05]:
                x = 4.13 - 0.41 * b * b
                if a > 0.8:
                    dot(
                        (
                            3.12 + (x - 3.12) * (a - 0.8) * 5,
                            b * ((a - 0.8) * 5) ** 1.4,
                            0.28,
                        ),
                        0.069,
                    )
                if j == 3:
                    for m in range(5):
                        f = (dt * 1.16 + m * 0.18) % 1
                        dot(
                            (
                                x + 0.10 + 0.187 * f,
                                b + 0.103 * sin(m * 4 + dt) * f,
                                0.22,
                            ),
                            0.028,
                            "e68509",
                        )
    gl.show(dots)
    fade = min(1, sec * 3.8 if k else 1, (span - sec) * 3.8)
    return gl.end(focus=0.66, aperture=0.43, fade=fade)


if __name__ == "__main__":
    start = time.time()
    if "render" in sys.argv:
        total = round((sc[-1]["end"] + 4) * fps)
        pipe = subprocess.Popen(
            [
                imageio_ffmpeg.get_ffmpeg_exe(),
                "-loglevel",
                "error",
                "-y",
                "-f",
                "rawvideo",
                "-pix_fmt",
                "rgba",
                "-s",
                "1920x1080",
                "-r",
                str(fps),
                "-i",
                "-",
                "-vf",
                "vflip,format=yuv420p",
                "-c:v",
                "libx264",
                "-preset",
                "veryfast",
                "-crf",
                "16",
                "-threads",
                "5",
                "cache/clean.mp4",
            ],
            stdin=subprocess.PIPE,
        )
        for i in range(total):
            pipe.stdin.write(frame(i / fps))
            if i % 120 == 0:
                print(i, total, round(time.time() - start, 1), flush=True)
        pipe.stdin.close()
        assert pipe.wait() == 0
    else:
        sheet = Image.new("RGB", (1440, 5 * 405), "white")
        for i, ch in enumerate(sc + [{"end": sc[-1]["end"] + 4}]):
            t = ch["end"] - 3
            im = (
                Image.frombytes("RGBA", (W, H), frame(t))
                .transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                .convert("RGB")
            )
            im.save(f"cache/view{i}.jpg", quality=94)
            sheet.paste(im.resize((480, 270)), (480 * (i % 3), 270 * (i // 3)))
        sheet.crop((0, 0, 1440, 1350)).save("cache/sample.jpg", quality=94)
        print(time.time() - start)
