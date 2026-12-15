"use strict";
const $ = (id) => document.getElementById(id);
const video = $("film"),
  sound = $("listen"),
  experiment = $("explain");
let player = video,
  current = -1,
  shortcuts = true;
try {
  shortcuts = localStorage.getItem("tissues-keys") !== "off";
} catch {}
// Browsers commonly block external caption requests under file://.
if (location.protocol === "file:" && typeof VTTCue === "function") {
  const track = video.querySelector("track");
  track.remove();
  const local = video.addTextTrack("captions", "English", "en");
  local.mode = "hidden";
  for (const ch of chapters)
    for (const [start, end, text] of ch.lines)
      local.addCue(new VTTCue(start, end + 0.14, text));
}
const slides = chapters.map((_, i) => "scene" + i);
const stamp = (t) =>
  String(Math.floor(t / 60)).padStart(2, "0") +
  ":" +
  String(Math.floor(t % 60)).padStart(2, "0");
const press = (el, b) => el.setAttribute("aria-pressed", String(b));
$("chapters").innerHTML = chapters
  .map(
    (ch, i) =>
      "<button><b>" +
      String(i + 1).padStart(2, "0") +
      "</b><span>" +
      ch.title +
      "</span><time>" +
      stamp(ch.start) +
      "</time></button>",
  )
  .join("");
const buttons = [...$("chapters").children];
buttons.forEach(
  (b, i) =>
    (b.onclick = () =>
      jump(
        chapters[i].start + 0.46,
        !player.paused,
        window.innerWidth <= 1040,
      )),
);
function update() {
  const t = player.currentTime;
  const n = Math.max(
    0,
    chapters.findLastIndex((ch) => ch.start <= t),
  );
  const ch = chapters[n];
  if (n !== current) {
    buttons.forEach((b, i) => b.setAttribute("aria-current", String(i === n)));
    $("where").textContent = String(n + 1).padStart(2, "0") + "  /  " + ch.loc;
    const still = $("still").querySelector("img");
    still.src = "media/" + slides[n] + ".jpg";
    still.alt = descriptions[n];
    current = n;
  }
  const phrase = ch.lines.findLast((l) => l[0] <= t);
  $("words").textContent =
    t >= ch.end
      ? "Created by Dr. Victor Garcia Martinez, MSN-FNP, RN · Lone Star College-North Harris"
      : phrase?.[2] || (n === 0 ? ch.lines[0][2] : descriptions[n]);
  $("watch").textContent = player.ended
    ? "Replay journey"
    : player.paused
      ? "Play journey"
      : "Pause journey";
}
function toggle() {
  if (player.paused)
    player.play().catch(() => {
      $("words").textContent = "Use the media controls to start playback.";
    });
  else player.pause();
}
function jump(t, resume = false, focus = false) {
  experiment.pause();
  player.pause();
  player.currentTime = t;
  update();
  if (resume) toggle();
  if (focus) {
    $("journey").focus();
    $("journey").scrollIntoView({ block: "start" });
  }
}
function mode(reduce) {
  const next = reduce ? sound : video;
  if (next === player) return;
  player.pause();
  const t = player.currentTime;
  next.preload = "metadata";
  next.volume = player.volume;
  next.muted = player.muted;
  next.playbackRate = player.playbackRate;
  next.currentTime = t;
  player = next;
  video.hidden = reduce;
  $("still").hidden = !reduce;
  press($("motion"), reduce);
  $("cc").hidden = reduce;
  update();
}
$("watch").onclick = toggle;
$("motion").onclick = () => mode(player === video);
document.addEventListener("lsc-accessibility-change", (e) =>
  mode(e.detail.reduceMotion),
);
mode(window.LSCAccessibility?.prefersReducedMotion() || false);
for (const el of [sound, video]) {
  for (const ev of ["play", "timeupdate", "pause", "ended", "seeked"])
    el.addEventListener(ev, () => {
      if (el === player) update();
    });
  el.onplay = () => experiment.pause();
  el.onratechange = () => {
    if (el === player) {
      $("rate").value = el.playbackRate + "×";
      experiment.playbackRate = el.playbackRate;
    }
  };
  el.onvolumechange = () => {
    experiment.volume = el.volume;
    experiment.muted = el.muted;
  };
}
experiment.onplay = () => player.pause();
$("rate").onchange = () =>
  (player.defaultPlaybackRate = player.playbackRate =
    parseFloat($("rate").value));
function captions() {
  const track = video.textTracks[0];
  track.mode = track.mode === "showing" ? "disabled" : "showing";
  press($("cc"), track.mode === "showing");
}
$("cc").onclick = captions;
video.textTracks.onchange = () =>
  press($("cc"), video.textTracks[0].mode === "showing");
update();
function showDialog(script) {
  player.pause();
  experiment.pause();
  $("dialogtitle").textContent = script ? "Transcript" : "Keyboard shortcuts";
  $("inside").innerHTML = script
    ? '<a href="transcript.txt">Descriptive transcript</a>' +
      chapters
        .map(
          (ch, i) =>
            "<h3>" +
            ch.title +
            '</h3><p class="muted">' +
            descriptions[i] +
            "</p>" +
            ch.lines
              .map(
                ([t, end, s]) =>
                  '<button data-sec="' +
                  t +
                  '"><time>' +
                  stamp(t) +
                  "</time>" +
                  s +
                  "</button>",
              )
              .join(""),
        )
        .join("")
    : "<p><b>K</b> plays or pauses the journey.</p><p><b>J</b> goes back 10 seconds. <b>L</b> skips ahead 10 seconds.</p><p><b>C</b> toggles video captions.</p><p><b>T</b> opens the transcript. Select a line to hear it.</p><p><b>Alt + A</b> opens accessibility preferences.</p><p><b>Escape</b> closes a dialog.</p><p>These shortcuts are active outside media controls, form fields and dialogs.</p>";
  if (!script) {
    const label = document.createElement("label"),
      checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.checked = shortcuts;
    checkbox.onchange = () => {
      shortcuts = checkbox.checked;
      try {
        localStorage.setItem("tissues-keys", shortcuts ? "on" : "off");
      } catch {}
    };
    label.append(checkbox, "Enable single-letter shortcuts");
    $("inside").prepend(label);
  }
  $("modal").showModal();
  $("modal").scrollTop = 0;
}
$("inside").onclick = (e) => {
  const b = e.target.closest("[data-sec]");
  if (b) {
    $("modal").close();
    jump(+b.dataset.sec, true, true);
  }
};
$("script").onclick = () => showDialog(true);
$("keys").onclick = () => showDialog(false);
$("close").onclick = () => $("modal").close();
document.addEventListener("keydown", (e) => {
  if (
    !shortcuts ||
    e.altKey ||
    e.ctrlKey ||
    e.metaKey ||
    document.querySelector("dialog[open]") ||
    e.target.closest("input,select,audio,video,textarea")
  )
    return;
  const key = e.key.toLowerCase();
  if (key === "k") toggle();
  if (key === "j" || key === "l")
    jump(
      Math.max(
        0,
        Math.min(
          player.duration || chapters.at(-1).end + 4,
          player.currentTime + (key === "j" ? -10 : 10),
        ),
      ),
      !player.paused,
    );
  if (key === "c" && player === video) captions();
  if (key === "t") showDialog(true);
});

// Keep each exercise in progress when learners switch to the atlas or another activity.
document.querySelector(".studyLink").onclick = () => {
  player.pause();
  experiment.pause();
};
document.querySelectorAll("[data-view]").forEach((button) => {
  button.onclick = () => {
    player.pause();
    experiment.pause();
    document
      .querySelectorAll("[data-view]")
      .forEach((b) => press(b, b === button));
    document
      .querySelectorAll(".activity")
      .forEach((panel) => (panel.hidden = panel.id !== button.dataset.view));
  };
});
function shuffle(items) {
  const pool = [...items];
  for (let j = pool.length - 1; j > 0; j--) {
    const i = Math.floor(Math.random() * (j + 1));
    [pool[i], pool[j]] = [pool[j], pool[i]];
  }
  return pool;
}
function photo(pic, tissue) {
  pic.src = "slides/" + tissue.id + ".jpg";
  pic.alt = tissue.shape;
}
function deck(root, title, build) {
  let cards, n, points;
  function restart(focus = true) {
    cards = build();
    n = points = 0;
    render(focus);
  }
  function render(focus) {
    const { item, prompt, choices, why, correct } = cards[n];
    if (item) photo($("specimen"), item);
    root.innerHTML =
      '<div class="row"><h2 class="grow">' +
      title +
      '</h2><button class="reset">Restart</button></div>' +
      '<p class="muted">' +
      (n + 1) +
      " of " +
      cards.length +
      ' · <span class="points">' +
      points +
      "</span> correct on the first try</p>" +
      '<h3 tabindex="-1">' +
      prompt +
      '</h3><div class="answers"></div>' +
      '<p class="feedback" role="status"></p><button class="primary advance" hidden>Next</button>';
    const next = root.querySelector(".advance");
    const status = root.querySelector(".feedback");
    const answers = root.querySelector(".answers");
    root.querySelector(".reset").onclick = () => restart();
    if (focus) {
      root.querySelector("h3").focus({ preventScroll: true });
      (item ? $("identify") : root).scrollIntoView({ block: "start" });
    }
    let first = true,
      solved = false;
    choices.forEach((choice, i) => {
      const b = document.createElement("button");
      b.textContent = choice;
      b.onclick = () => {
        if (solved || b.getAttribute("aria-disabled") === "true") return;
        b.setAttribute("aria-disabled", "true");
        if (i !== correct) {
          first = false;
          b.textContent = choice + " · Try again";
          b.className = "miss";
          status.textContent =
            "Try another answer. " +
            (item
              ? item.shape
              : "Look for the choice that connects the structure with its function.");
          return;
        }
        solved = true;
        if (first) points++;
        root.querySelector(".points").textContent = points;
        b.textContent = choice + " · Correct";
        b.className = "success";
        for (const other of answers.children)
          other.setAttribute("aria-disabled", "true");
        status.textContent = "Correct. " + why;
        if (n === cards.length - 1) {
          status.textContent +=
            " You finished with " +
            points +
            " of " +
            cards.length +
            " correct on the first try.";
          next.textContent = "Try a new round";
        }
        next.hidden = false;
      };
      answers.append(b);
    });
    next.onclick = () => {
      n++;
      if (n === cards.length) restart();
      else render(true);
    };
  }
  restart(false);
}
function specimenCard(t, show) {
  const similar = shuffle(atlas.filter((a) => a !== t && a.group === t.group));
  const rest = shuffle(atlas.filter((a) => a !== t && a.group !== t.group));
  const options = shuffle([t, ...similar.concat(rest).slice(0, 3)]);
  return {
    item: show ? t : null,
    prompt: show ? "Which tissue is shown?" : t.job,
    choices: options.map((x) => x.name),
    correct: options.indexOf(t),
    why: t.name + " · " + t.site + ". " + (show ? t.job : t.shape),
  };
}
deck($("idRound"), "Identify a slide", () => {
  // One representative from each family, then four more. Omit labeled slides.
  const pool = atlas.filter((t) => ![21, 22].includes(t.id));
  const four = ["Epithelial", "Connective", "Muscle", "Nervous"].map(
    (group) => shuffle(pool.filter((t) => t.group === group))[0],
  );
  return shuffle(
    four.concat(shuffle(pool.filter((t) => !four.includes(t))).slice(0, 4)),
  ).map((t) => specimenCard(t, true));
});
deck($("jobRound"), "Which tissue performs this function?", () =>
  shuffle(atlas).map((t) => specimenCard(t, false)),
);
deck($("testRound"), "Check your understanding", () =>
  shuffle(questions).map(([prompt, choices, correct, why]) => ({
    prompt,
    choices,
    correct,
    why,
  })),
);

atlas.forEach((t, i) => $("slide").add(new Option(t.id + " · " + t.name, i)));
function selectSlide(i) {
  i = (i + atlas.length) % atlas.length;
  $("slide").selectedIndex = i;
  const t = atlas[i];
  photo($("atlasPic"), t);
  $("full").href = $("atlasPic").src;
  $("facts").innerHTML =
    '<p class="muted">' +
    t.group +
    " tissue · Station " +
    t.id +
    "</p><h3>" +
    t.name +
    "</h3><p><b>Structure</b> " +
    t.shape +
    "</p><p><b>Location</b> " +
    t.site +
    ".</p><p><b>Function</b> " +
    t.job +
    "</p>";
  $("revisit").hidden = t.chapter === undefined;
  $("revisit").onclick = () =>
    jump(chapters[t.chapter].start + 0.38, true, true);
}
$("slide").onchange = () => selectSlide($("slide").selectedIndex);
$("nextSlide").onclick = () => selectSlide($("slide").selectedIndex + 1);
$("prevSlide").onclick = () => selectSlide($("slide").selectedIndex - 1);
selectSlide(0);
problems.forEach(([s], i) => $("condition").add(new Option(s, i)));
function reveal(visible) {
  $("effect").hidden = !visible;
  $("reveal").textContent = visible ? "Hide explanation" : "Reveal explanation";
  $("reveal").setAttribute("aria-expanded", String(visible));
  if (!visible) experiment.pause();
}
function setCase() {
  const i = $("condition").selectedIndex;
  reveal(false);
  const [, question, scene] = problems[i];
  $("predict").textContent = question;
  $("result").textContent = cases[i];
  experiment.src = "media/case" + i + ".mp3";
  $("casepic").src = "media/scene" + scene + ".jpg";
  $("casepic").alt = descriptions[scene];
}
$("condition").onchange = setCase;
$("reveal").onclick = () => reveal($("effect").hidden);
setCase();
