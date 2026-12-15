"""Prepare local LP1 images and accessible visual descriptions."""

import json
import os
import shutil
from pathlib import Path

from PIL import Image
from script import lessons

os.chdir(Path(__file__).resolve().parent)
from specimens import photos

atlas = Path("../app/slides")
atlas.mkdir(exist_ok=True)
indices = [0, 3, 4, 6, 8, 9, 12, 13, 15, 18, 19, 21, 26, 28, 29, 31, 33, 36, 38]
sources = []
for i in indices:
    p = photos[i]
    key = p.name[5:7]
    assert key.isdigit(), key
    im = Image.open(p).convert("RGB")
    im.thumbnail((1400, 1150), Image.Resampling.LANCZOS)
    im.save(atlas / (key + ".jpg"), quality=92, optimize=True)
    sources.append(key + "  " + p.name)
Path("sources.txt").write_text(
    "LP1 teaching images from the supplied 05 Tissue folder. Numbers match the lab stations.\n\n"
    + "\n".join(sources)
    + "\n\nFilm, in order of appearance\n"
    + "\n".join(photos[i].name for _, _, i, _ in lessons if i is not None)
    + "\n"
)
descriptions = [
    "An exploded view of the small intestine shows a pink sheet of columnar cells, a loose mesh, tapered muscle cells and a branching purple neuron. Gold dots represent nutrients.",
    "A brush border projects into the lumen. Gold dots enter tall pink cells with purple nuclei near their bases. A thin teal basement membrane supports the row. The micrograph shows tall cells bordering a space.",
    "Pairs of blue dots pass through a flat sheet. The lung micrograph shows large air spaces separated by thin walls.",
    "Cells form a stack. The upper cells flatten and some shed while deeper cells remain. A section of the esophagus shows the many layers.",
    "Broad pink fibers and thin blue fibers cross around scattered green fibroblasts. Gold dots pass through open spaces. The micrograph shows a loose mesh.",
    "Parallel bundles of wavy collagen straighten as the tendon lengthens. Narrow purple nuclei lie between the bundles in the model and micrograph.",
    "Red discs with central depressions turn in a stream of plasma. A larger white blood cell passes among them. The smear shows pale centers in many red cells.",
    "Long striped cylinders shorten and thicken. Many purple nuclei sit near the edges. The micrograph shows fine alternating bands across the fibers.",
    "Striped branches connect at dark discs. Gold points mark electrical activity and the network contracts. The micrograph shows fibers with central nuclei.",
    "Unstriped spindle-shaped cells shorten in sequence. A single dark nucleus lies at the center of each. Elongated nuclei stand out in the micrograph.",
    "A purple cell body receives signals from dendrites on the left. A gold pulse travels right along an axon wrapped in green segments of myelin. Dots cross the gap at the terminals. The micrograph shows large cells with branching processes.",
    "The four models come back together. A neuron signals near the shortening muscle cells. The overlying fibrous mesh supports the absorbing surface.",
]
Path("../app/descriptions.js").write_text(
    "const descriptions = " + json.dumps(descriptions, indent=2) + ";\n"
)
chapters = json.loads(Path("cache/scenes.json").read_text())
lines = [
    "Tissues | Structure, location and function",
    "BIOL 2401   /   Chapter 5",
    "Created by Dr. Victor Garcia Martinez, MSN-FNP, RN",
    "Associate Professor",
    "Lone Star College-North Harris",
    "American English narration with Kokoro af_heart.",
    "The models are schematic. Sizes and motion are illustrative.",
]
for i, ch in enumerate(chapters):
    m, s = divmod(int(ch["start"]), 60)
    lines.extend(
        [
            "",
            f"{m:02}:{s:02}  {ch['title']}  |  {ch['loc']}",
            "",
            "Visual description. " + descriptions[i],
            "",
            *[l[2] for l in ch["lines"]],
        ]
    )
lines.extend(
    [
        "",
        "04:45  Closing credits with the instructor portrait, name, role, college logo and narration credit.",
    ]
)
Path("../app/transcript.txt").write_text("\n".join(lines) + "\n", encoding="utf8")
Path("../Video").mkdir(exist_ok=True)
shutil.copy("../app/transcript.txt", "../Video/Tissues.txt")
