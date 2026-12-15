"""Decode both films and check timed text against the source narration."""

import hashlib
import json
import os
from pathlib import Path

import av

os.chdir(Path(__file__).resolve().parents[1])
chapters = json.loads(Path("production/cache/scenes.json").read_text())
speech = " ".join(l[2] for c in chapters for l in c["lines"])
vtt = Path("app/media/English.vtt").read_text(encoding="utf8").strip().split("\n\n")[1:]
assert speech == " ".join(" ".join(c.splitlines()[1:]) for c in vtt)


def seconds(t):
    h, m, s = t.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


last = 0
for c in vtt:
    a, b = map(seconds, c.splitlines()[0].split(" --> "))
    assert (
        last <= a < b
        and len(c.splitlines()) <= 3
        and all(len(s) <= 42 for s in c.splitlines()[1:])
    )
    last = b
print(
    len(vtt),
    "timed captions match",
    sum(len(c["lines"]) for c in chapters),
    "spoken passages",
)
for file, w in [("Video/Tissues.mp4", 1920), ("app/media/tissues.mp4", 1280)]:
    p = Path(file)
    with av.open(file) as container:
        print(
            p, p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest(), flush=True
        )
        print(
            [
                (s.type, s.codec_context.name, s.frames)
                for s in container.streams
                if s.type != "data"
            ]
        )
        v = container.streams.video[0]
        v.thread_type = "AUTO"
        assert v.width == w and v.height == w * 9 // 16 and v.average_rate == 24
        assert len(container.streams.subtitles) == int(w == 1920)
        assert len(container.chapters()) == (13 if w == 1920 else 0)
        n = m = 0
        for pkt in container.demux(v, container.streams.audio[0]):
            for frame in pkt.decode():
                if isinstance(frame, av.VideoFrame):
                    n += 1
                else:
                    m += frame.samples
        print(
            "Frames", n, "audio samples", m, "seconds", round(m / 48000, 3), flush=True
        )
        assert n == 6954 and abs(n / 24 - m / 48000) < 0.09 and last < n / 24
