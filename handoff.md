# Tissues handoff

Prepared December 15, 2026 for Dr. Victor Garcia Martinez, MSN-FNP, RN, Associate Professor, Lone Star College-North Harris.

## Current state

The instructor reviewed the video and approved publication on December 15, 2026. The [standalone Netlify lesson](https://dr-garcia-tissues.netlify.app/) uses [victogarcia4/tissues_structure_location_and_functions](https://github.com/victogarcia4/tissues_structure_location_and_functions) on main. There is no dependency on the CH03 or CH04 websites.

- `Video/Tissues.mp4` is the 1920 × 1080 master with selectable English text, AAC audio and 12 chapters plus credits. It is 131,180,527 bytes. The VTT and descriptive text companion are in the same folder.
- `app/index.html` is the static lesson. The web film at `app/media/tissues.mp4` is 1280 × 720, 49,874,677 bytes. Both films contain 6,954 frames at 24 fps, approximately 4 minutes 50 seconds.
- `tissues-netlify.zip` contains the contents of app at the archive root. The full HD master, ZIP, weights, raw lecture sources, original photos, earlier templates and intermediate renders stay outside Git. The original three CH04 template files are preserved locally under `production/cache/ch04`.
- Netlify configuration is in `netlify.toml`. The dedicated site is dr-garcia-tissues. The publish directory is app, with no build command.

## Instructional and source notes

The lesson emphasizes recognizing structure, predicting function and identifying locations. It is a selective overview. The source chapter also covers membranes, gland classification and additional tissue subtypes in greater detail. Questions are original, ungraded practice.

- `Tissues overview.md` supplied four scripts and visual descriptions. The new narrative and examples link the four families through digestive function.
- `Ch 05.docx.doc.md`, sections 5.1–5.3 and 5.5–5.6, guided the junction, cell, matrix, muscle and neuron vocabulary. Hole’s Human Anatomy & Physiology, 15th edition, Chapter 5 lecture slides 2–5, 7–17, 19–22, 24–34, 37–39 and 41 guided the comparisons.
- The LP1 images from `05 Tissue` are listed in [production/sources.txt](production/sources.txt). The film uses ten micrographs. The atlas uses 19 specimens from stations 17–36, omitting the classification chart at 23. The identification exercise also excludes the labeled images at 21 and 22. The image files were supplied for this project. Their public redistribution rights have not been independently confirmed.
- The player, accessible controls, renderer and packaging adapt local CH03 Cell Organelles materials. CH04 Cellular Respiration guided the chapter plan and narrated cases. The original campus logo and portrait are from the Lone Star teaching assets. The two supplied chapter hubs were checked to identify the reference lessons.
- Models are schematic. Nuclei are accentuated for visibility. Matrix fibers, intestinal layers and cell proportions are simplified. Blue pairs stand for oxygen, gold dots for nutrients or electrical activity. Signal direction, contraction and absorption are illustrative. The neuron is a general example, not a reconstruction of a specific intestinal circuit. The film illustrates major differences and uses a slow teaching timescale.

## Rebuilding on Windows

The app itself needs only a browser. For a local HTTP review, run `python production/preview.py` and open [localhost](http://127.0.0.1:4515/). Only app is served. Direct file playback also has a caption fallback.

Production used Python 3.12, the Intel Arc GPU, OpenGL 3.3, Segoe UI and the versions in `production/requirements.txt`. Restore the LP1 originals under `05 Tissue` with the supplied names. Set KOKORO_DIR to the folder containing kokoro-v1.0.onnx and voices-v1.0.bin. Run from the project root. Package generation replaces both films, so preserve any prior version you plan to keep.

~~~powershell
python -m pip install -r production/requirements.txt
python -X utf8 production/voice.py
python -X utf8 production/movie.py
python -X utf8 production/movie.py render
python -X utf8 production/package.py
python -X utf8 production/study_media.py
python -X utf8 production/verify.py
python -X utf8 production/archive.py
~~~

Edit narration and prompts in `production/script.py`. The American English voice uses af_heart at speed 1.02. Cue boundaries follow synthesized speech segments. Subdivisions within longer segments estimate timing by character length. When changing a scene, review the action timing in movie.py, descriptions in study_media.py and atlas links in app/atlas.js. Refresh expected frame counts and timestamps if duration changes. Clear cached speech if changing model or voice speed.

## Checks on December 15

- PyAV decoded all frames and audio from both MP4s, verified dimensions, chapter count, subtitle presence in the master and audio length. The 74 WebVTT cues match the text of 38 synthesized passages. Inspected representative frames for each section, the closing credits and excerpts of the narration.
- Chrome via Playwright passed all 12 chapter seeks, playback, speed, captions, transcript seek, still-frame listening, shortcut settings and direct file playback with 38 fallback cues. All 19 atlas images opened and the video link was tested. Four case recordings played. Completed the eight-image round, 19 function matches and ten quiz items, including retry, first-attempt scoring and resets.
- All five activity panels fit at 320, 390, 768, 1024, 1366 and 1440 CSS pixels with default settings and 200% text with extended spacing and high contrast. Verified Alt+A, preference persistence, reset, operating-system reduced motion and storage unavailable. No page exceptions or HTTP errors in the completed local test.
- Full human narration and caption review, assistive technology, physical devices and other browsers remain open. Automated testing does not establish accessibility certification or institutional approval.

## Production verification, December 15, 2026

Netlify published GitHub commit 998bc0e from main at [dr-garcia-tissues.netlify.app](https://dr-garcia-tissues.netlify.app/). All 49 public files matched the Git blobs. The web MP4 returned HTTP 206 for an interior byte range and the captions returned text/vtt. The approved video and exercises are unchanged.

Chrome tests on the public URL passed all 12 chapter seeks, playback and speed changes, 74 captions, transcript navigation, still-frame mode, keyboard shortcuts, 19 atlas images, chapter review, four case recordings and complete rounds of all three scored exercises. Reflow, saved preferences, reset, reduced motion and blocked storage checks also passed. Human and device reviews listed above remain separate.

## SHA-256

~~~text
2d55134aeba51e99f7eb2d3982d6d08812eaf463e01000ce76da9588853c77cc  Video/Tissues.mp4
81e81c7fb74265fa253c53813274a43538efc462b5dbde9622a0d1fc826edcd8  app/media/tissues.mp4
~~~
