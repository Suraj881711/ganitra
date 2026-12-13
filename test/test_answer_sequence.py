"""Wave 24 (Suraj, 12 Nov 2026, ~23:44 IST): THE ANSWER
SEQUENCE + chatbox polish.

The complaint: after a question, the answer "pura kachra ki
tarah lagta hai, sequence mai nahi lagta bilkul bhi". Audit:
addAnswerBubble appended the final answer FIRST, Teacher's
Advice before the steps, the action buttons mid-bubble, and
the steps LAST inside a collapsed <details>; templates/
answer.html had the same scramble; the action buttons were
styled by three competing rulesets plus an invisible halo,
so they never rendered truly equal (~46x37 measured live).

The fix pinned here: both renderers assemble ONE reading
sequence — steps (open, plain UNNUMBERED lines) → plain
answer line, all inside the one bordered CARD → icon row
BELOW/OUTSIDE the card → on-demand panels (advice /
methods) → full-solution link. The jsdom test drives the
REAL rendered chat page (fetch stubbed) and asserts the
DOM order of a produced answer; Wave 21/22 Teach +
narration and the Wave 23 boy writer are asserted intact
in sequence.

SPEC CHANGE (Suraj, 13 Nov 2026 ~00:00 IST, Muse-row
screenshot "aise use karana hai"): the action row is
BORDERLESS — plain outline glyphs, no background, no border,
no labels, muted ink, equal tap size via equal padding, and
More Methods is the "•••" ellipsis. This overrides the boxed
36x36 buttons first shipped.
DESIGN CHANGE (same night ~00:08–00:16 IST): Teacher's
Advice is ON-DEMAND (fifth sign, lightbulb; hidden by
default — the default flow no longer contains visible
advice); glyphs shrink to 18px; the five signs form one
TIGHT left-aligned cluster (2px gap); step NUMBERING IS
REMOVED entirely ("bs solve kar — 1,2,3 likhne ki jarurat
nahi hai"); and finally the whole solve + answer sit
inside the ONE bordered card while the icon row renders
BELOW/OUTSIDE it, with the answer as a NORMAL plain bold
line — no highlight box, no tint ("ans itna highlight nahi
karna, bas normal hona chahiye"). An in-between "big hero
answer box" instruction (~00:12 IST) was superseded.
FONT SCALE (same night, corrected — "bahut jyada hai"):
chat body/steps 14px, handwriting steps 15px, question/
composer 14px, final answer 15.5px, section headings 13px
(wave 27: 13 / 14 / 13.5 / 14.5 / 12),
line-height ~1.65.
WAVE 120 (Suraj, 17 Nov 2026): three card changes on his
orders — (1) the "STEP-BY-STEP SOLUTION" heading over the
steps is REMOVED (the <summary> element survives, empty
and display:none, because a <details> needs one and the
board hosts measure it; the 12px font pin below still
applies to it); (2) the Teach (play) sign is REMOVED from
the icon row — speaker (Listen) only; the playback
machinery stays in the page, dormant and unreachable, so
test_teach_and_boy_hooks_survive still pins its hooks;
(3) the standalone "Full solution page →" link under the
card is GONE — the same POST /solve form is now the FIRST
item inside the ••• panel, and the ••• sign + panel ride
on EVERY answer card (a plain answer's row is now
copy / listen / methods, and its wrap order gains the
panel at the end).
WAVE 122 (Suraj, 17 Nov 2026): the four Wave-118 decision
items are approved, each CONDITIONAL — (1) fresh-turn
streaming reveal, (2) the final-answer BOX on SOLVED
answers only (the "no highlight box" rule above is
superseded by his approval under that one condition;
non-solved cards keep the plain line), (3) follow-up chips
under a solved live answer only, (4) "Step N" labels via a
data attribute + CSS ::before when a card shows 2+ solving
lines (the step TEXT stays byte-identical, so the
stepTexts pins below still hold verbatim). The conditions
themselves are pinned in test_wave122.py.
"""
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / "templates" / "index.html").read_text(encoding="utf-8")
ANSWER = (ROOT / "templates" / "answer.html").read_text(encoding="utf-8")
CSS = (ROOT / "static" / "style.css").read_text(encoding="utf-8")


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("GANITRA_DB_PATH", str(tmp_path / "users.db"))
    monkeypatch.setenv("MPLCONFIGDIR", "/tmp/mplconfig")
    from app import create_app
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


# --- Source-level sequence pins --------------------------------

def test_chat_assembly_single_ordered_block():
    asm = INDEX[INDEX.index("/* Wave 24: THE reading sequence"):]
    asm = asm[:asm.index("log.appendChild(wrap);")]
    # Wave 212 removed the internal badge. The current card is
    # intro -> working -> graph/figure -> answer; all extras
    # stay outside the card in the answer-wrap.
    seq = [
        "if (introEl) div.appendChild(introEl);",
        "if (stepsSection) div.appendChild(stepsSection);",
        "if (graphImg) div.appendChild(graphImg);",
        "if (figureEl) div.appendChild(figureEl);",
        "div.appendChild(ans);",
        "wrap.appendChild(div);",
        "if (actions.children.length) wrap.appendChild(actions);",
        "if (chipsEl) wrap.appendChild(chipsEl);",
        "if (adviceEl) wrap.appendChild(adviceEl);",
        "if (methodsPanel) wrap.appendChild(methodsPanel);",
    ]
    pos = [asm.find(item) for item in seq]
    assert all(p >= 0 for p in pos), list(zip(seq, pos))
    assert pos == sorted(pos)

def test_chat_no_early_appends():
    # The solve card and answer extras each enter the DOM once.
    assert INDEX.count("div.appendChild(ans);") == 1
    assert INDEX.count("wrap.appendChild(div);") == 1
    assert "div.appendChild(badge);" not in INDEX
    # Full Solution remains a single row inside the Methods
    # panel; it must never be appended into the main answer card.
    assert INDEX.count("methodsPanel.appendChild(full);") == 1
    assert "wrap.appendChild(full);" not in INDEX
    for gone in ("div.appendChild(expl);",
                 "div.appendChild(card);", "div.appendChild(det);",
                 "div.appendChild(img);"):
        assert gone not in INDEX

def test_chat_steps_open_unnumbered_and_answer_plain():
    assert 'det.className = "steps-section";' in INDEX
    assert "det.open = true;" in INDEX
    # NO numbering (Suraj: "1,2,3 likhne ki jarurat nahi"):
    # the seq badge class is gone from the steps list.
    assert '"steps notebook seq"' not in INDEX
    # Wave 68: the notebook/copy-style panel is OUT of the
    # chat answer flow (Suraj's chat-overhaul order) — the
    # chat steps are a plain list now. The classic answer
    # PAGE keeps its notebook (test_answer_template_sequence
    # below still pins it there).
    assert '"steps notebook"' not in INDEX
    assert 'ol.className = "steps";' in INDEX
    # NO answer box in the chat (Suraj: "ans itna highlight
    # nahi karna") — a plain line inside the card, and the
    # row/panels live in the wrap outside the card.
    assert "ansBox" not in INDEX
    assert "final-answer" not in INDEX
    assert "div.appendChild(ans);" in INDEX
    assert 'wrap.className = "answer-wrap";' in INDEX


def test_advice_on_demand_static():
    # Design change: the advice card starts hidden and is
    # toggled by the bulb sign (fifth in the row).
    assert "card.hidden = true;" in INDEX
    assert "ICON_ADVICE" in INDEX
    assert 'adviceBtn.dataset.action = "advice";' in INDEX
    assert "M9 18h6" in INDEX  # lightbulb glyph path
    assert ".advice-card[hidden]" in CSS


def test_teach_and_boy_hooks_survive():
    assert "function startTeachPlayback()" in INDEX
    # Wave 25: narration is fed the bubble's displaySteps
    # (the solver steps minus a trailing answer restatement).
    assert "narrateSolution(displaySteps" in INDEX
    assert "showBoyWriter();" in INDEX
    assert "scheduleBoyWriterHide();" in INDEX
    assert "if (boyBroken || !stepsDet) return;" in INDEX


def test_answer_template_sequence():
    order = [
        ANSWER.index("{%- if lang_requested and explanation %}"),
        ANSWER.index("{% if result.steps %}"),
        ANSWER.index("{% if result.image %}"),
        ANSWER.index("{% if result.figure %}"),
        ANSWER.index('class="final-answer"'),
        ANSWER.index('class="ans-icons"'),
        ANSWER.index('class="advice-card"'),
    ]
    assert order == sorted(order)
    # Current classic answer-page hooks remain intact.
    assert 'class="steps notebook handwriting-on" id="steps-list"' in ANSWER
    assert 'id="hw-toggle"' in ANSWER
    assert 'id="teach-toggle"' in ANSWER
    assert 'class="answer-big"' in ANSWER

# --- CSS pins ----------------------------------------------------

def test_final_answer_box_css():
    # The classic /solve page keeps its answer box.
    assert ".final-answer {" in CSS
    assert "border-left: 4px solid var(--accent);" in CSS
    assert "rgba(47, 125, 110, .10)" in CSS
    assert ".final-answer .answer-big { margin: 0; }" in CSS
    # The chat answer remains plain and unboxed at 14.5px.
    marker = "body.chat-page .bubble .answer-big {\n  font-size: 14.5px"
    assert marker in CSS
    fa = CSS[CSS.index(marker):]
    fa = fa[:fa.index("}")]
    assert "background" not in fa and "border" not in fa
    # The wrap exists and extras sit outside the solve card.
    assert ".answer-wrap { min-width: 0; }" in CSS
    assert "padding-top: 2px; margin-top: 6px;" in CSS

def test_no_step_numbering_css():
    # Numbering REMOVED: no counter badges anywhere, and the
    # native markers are switched off on every steps list.
    assert "w24step" not in CSS
    assert "ol.steps.seq" not in CSS
    assert "ol.steps, #steps-list, .method-steps" in CSS
    assert "list-style-type: none" in CSS


def test_action_buttons_borderless_css():
    # Spec change (Muse-row screenshot): NO background, NO
    # border, NO halo; glyph 18px; equal tap size from the
    # same padding on every act-btn; muted ink. The row is
    # one TIGHT left-aligned cluster (2px gap).
    assert "background: transparent; border: none;" \
        " box-shadow: none;" in CSS
    assert ".act-btn::after" not in CSS
    assert ".act-btn svg { width: 18px; height: 18px; }" in CSS
    assert "padding: 10px 2px;" in CSS
    assert "color: var(--muted);" in CSS
    assert "justify-content: flex-start; gap: 2px;" in CSS
    w24 = CSS[CSS.index("Wave 24: the answer SEQUENCE"):]
    assert ".answer-actions .act-btn" in w24
    # State feedback is colour-only, never a box.
    assert ".teach-btn.teaching {" in w24
    assert "background: transparent; color: var(--accent);" \
        in w24


def test_methods_glyph_is_ellipsis():
    assert 'cx="5" cy="12" r="2"' in INDEX
    assert 'cx="12" cy="12" r="2"' in INDEX
    assert 'cx="19" cy="12" r="2"' in INDEX


def test_chat_font_scale_css():
    # Corrected sizes (Suraj: "bahut jyada hai").
    assert "body.chat-page .bubble { font-size: 13px;" \
        " line-height: 1.65; }" in CSS
    assert "font-size: 13.5px; line-height: 1.55;" in CSS
    assert "font-size: 14.5px; line-height: 1.5;" in CSS
    assert "font-size: 14px; line-height: 1.8;" in CSS
    assert "font-size: 12px; letter-spacing: .04em;" in CSS
    assert "text-transform: uppercase;" in CSS


def test_boy_rail_unchanged():
    assert ".bubble details.boy-host > ol.steps {" \
        " padding-right: 62px; }" in CSS


# --- Rendered answer page ----------------------------------------

def test_rendered_answer_page_order(client):
    r = client.post("/solve", data={"question": "x^2-5x+6=0"})
    assert r.status_code == 200
    body = r.get_data(as_text=True)
    i_steps = body.index('id="steps-list"')
    i_box = body.index('class="final-answer"')
    i_big = body.index('class="answer-big"')
    assert i_steps < i_box < i_big
    if 'class="advice-card"' in body:
        assert i_box < body.index('class="advice-card"')


def test_api_payload_and_cache_unchanged(client):
    from solver.answer_cache import cache_stats, clear_cache
    r = client.post("/api/solve", json={"question": "x^2-5x+6=0"})
    d = r.get_json() or {}
    assert d.get("ok") is True
    assert isinstance((d.get("result") or {}).get("steps"), list)
    for key in ("explanation", "advice", "methods"):
        assert key in d
    clear_cache()
    client.post("/api/solve", json={"question": "15 + 27"})
    hits_before = cache_stats()["hits"]
    client.post("/api/solve", json={"question": "15 + 27"})
    assert cache_stats()["hits"] > hits_before


# --- jsdom: the real chat page renders the sequence --------------

DRIVER_JS = r"""
const fs = require("fs");
let JSDOM;
try { ({ JSDOM } = require("jsdom")); }
catch (e) {
  console.log(JSON.stringify({ skipped: "jsdom unavailable" }));
  process.exit(0);
}
const pageFile = process.argv[2];
const payloadFile = process.argv[3];
const payloads = JSON.parse(fs.readFileSync(payloadFile, "utf8"));
const html = fs.readFileSync(pageFile, "utf8");
const LANDMARKS = [
  [".explain", "explain"],
  ["details.steps-section", "steps"],
  [".answer-big", "answer"],
  [".advice-card", "advice"],
  [".methods-panel", "methods"],
  [".answer-actions", "actions"]
];
function namesInOrder(bubble) {
  const sel = LANDMARKS.map(function (p) { return p[0]; }).join(",");
  return [...bubble.querySelectorAll(sel)].map(function (el) {
    for (const p of LANDMARKS) if (el.matches(p[0])) return p[1];
    return "?";
  });
}
async function scenario(payload) {
  const out = {};
  const dom = new JSDOM(html, {
    url: "https://localhost/",
    runScripts: "dangerously",
    pretendToBeVisual: true,
    beforeParse(window) {
      window.fetch = function (url) {
        return Promise.resolve({
          json: function () {
            return Promise.resolve(
              String(url).indexOf("/api/solve") >= 0
                ? payload : { ok: true });
          }
        });
      };
      if (!window.matchMedia) {
        window.matchMedia = function (q) {
          return { matches: false, media: q,
                   addEventListener: function () {},
                   removeEventListener: function () {},
                   addListener: function () {},
                   removeListener: function () {} };
        };
      }
      /* Speech stub: jsdom has no speechSynthesis, which
         would hide the Listen sign — the row must render all
         FOUR signs here exactly as in a real browser
         (Wave 120: the play/teach sign is gone). */
      if (!("speechSynthesis" in window)) {
        window.SpeechSynthesisUtterance = function (text) {
          this.text = text || ""; this.lang = "";
          this.rate = 1; this.pitch = 1; this.volume = 1;
          this.voice = null; this.onend = null;
          this.onerror = null; this.onboundary = null;
          this.addEventListener = function () {};
          this.removeEventListener = function () {};
        };
        window.speechSynthesis = {
          getVoices: function () { return []; },
          speak: function (u) {
            setTimeout(function () {
              if (u && typeof u.onend === "function") u.onend();
            }, 5);
          },
          cancel: function () {},
          addEventListener: function () {},
          removeEventListener: function () {},
          speaking: false, pending: false, paused: false
        };
      }
    }
  });
  const window = dom.window;
  const document = window.document;
  await new Promise(function (r) {
    if (document.readyState === "complete") r();
    else window.addEventListener("load", r);
  });
  const box = document.getElementById("q");
  const form = document.getElementById("chat-form");
  box.value = payload.question;
  form.dispatchEvent(new window.Event("submit",
    { bubbles: true, cancelable: true }));
  await new Promise(function (r) { setTimeout(r, 800); });
  const bubbles = [...document.querySelectorAll(".bubble.bot")];
  const bubble = bubbles[bubbles.length - 1];
  if (!bubble || !bubble.querySelector(".answer-big")) {
    out.error = "no answer bubble rendered";
    window.close();
    return out;
  }
  /* The card (bubble) holds ONLY the solve; the row and the
     panels live in the wrap, OUTSIDE and below the card. */
  const wrap = bubble.parentElement;
  out.wrapClass = wrap ? wrap.className : null;
  out.order = namesInOrder(wrap);
  out.cardOrder = namesInOrder(bubble);
  out.rowInBubble = !!bubble.querySelector(".answer-actions");
  const rowEl0 = wrap.querySelector(".answer-actions");
  out.rowParentWrap = !!rowEl0 && rowEl0.parentElement === wrap;
  out.firstChildClass = bubble.firstElementChild
    ? bubble.firstElementChild.className : null;
  const det = bubble.querySelector("details.steps-section");
  out.detOpen = det ? det.open : null;
  const ol = bubble.querySelector("ol.steps");
  out.olClasses = ol ? ol.className : null;
  out.stepTexts = ol
    ? [...ol.children].map(function (li) { return li.textContent; })
    : null;
  const ansEl = bubble.querySelector(".answer-big");
  out.answerText = ansEl ? ansEl.textContent.trim() : null;
  out.answerHasStepText = (ansEl && payload.result.steps)
    ? payload.result.steps.some(function (s) {
        return ansEl.textContent.indexOf(s) >= 0; })
    : null;
  out.answerHasAdvice = (ansEl && payload.advice)
    ? ansEl.textContent.indexOf(payload.advice) >= 0 : null;
  out.boxInBubble = !!bubble.querySelector(".final-answer");
  if (ansEl) {
    const acs = window.getComputedStyle(ansEl);
    out.answerStyle = { bg: acs.backgroundColor,
                        border: acs.borderTopStyle };
  }
  const panel = wrap.querySelector(".methods-panel");
  out.panelHidden = panel ? panel.hidden : null;
  const btns = [...wrap.querySelectorAll(
    ".answer-actions [data-action]")];
  out.actions = btns.map(function (b) { return b.dataset.action; });
  /* Wave 24 spec change: the row is BORDERLESS — assert no
     background, no border, no visible text label, and the
     equal tap size (same padding on every button). */
  out.btnStyles = btns.map(function (b) {
    const cs = window.getComputedStyle(b);
    return { pad: cs.padding, bg: cs.backgroundColor,
             border: cs.borderTopStyle,
             labels: [...b.children].every(function (el) {
               return el.tagName.toLowerCase() === "svg"
                 || el.classList.contains("sr-only"); }) };
  });
  const methodsBtn = wrap.querySelector(
    '[data-action="methods"]');
  out.methodsDots = methodsBtn
    ? methodsBtn.querySelectorAll("svg circle").length : null;
  /* Font scale (corrected sizes): step li (15px while the
     handwriting style is on, else the 14px body size), the
     final-answer line, the section heading, the composer. */
  const firstLi = ol ? ol.querySelector("li") : null;
  const sumEl = det ? det.querySelector("summary") : null;
  out.fonts = {
    step: firstLi
      ? window.getComputedStyle(firstLi).fontSize : null,
    answer: ansEl ? window.getComputedStyle(
      ansEl).fontSize : null,
    summary: sumEl
      ? window.getComputedStyle(sumEl).fontSize : null,
    composer: window.getComputedStyle(box).fontSize
  };
  /* Wave 120 probes: the steps heading renders NOTHING
     (empty, display:none summary); the Teach (play) sign
     is out of the row and the speaker stays; the Full
     Solution form rides inside the ••• panel — no form
     hangs anywhere else in the wrap. */
  out.summaryText = sumEl ? sumEl.textContent : null;
  out.summaryDisplay = sumEl
    ? window.getComputedStyle(sumEl).display : null;
  out.teachBtnPresent = !!wrap.querySelector(
    '[data-action="teach"]');
  out.listenBtnPresent = !!wrap.querySelector(
    '[data-action="listen"]');
  const fullForm = panel
    ? panel.querySelector('form[action="/solve"]') : null;
  out.fullFormInPanel = !!fullForm;
  out.fullBtnText = fullForm
    ? fullForm.querySelector("button").textContent : null;
  const fullHidden = fullForm
    ? fullForm.querySelector('input[name="question"]') : null;
  out.fullHiddenQ = fullHidden ? fullHidden.value : null;
  out.formsOutsidePanel = panel
    ? [...wrap.querySelectorAll("form")].filter(
        function (f) { return !panel.contains(f); }).length
    : null;
  /* Design change: the advice card exists but starts
     HIDDEN; the bulb sign toggles it below the row. Also
     probe the tight cluster + the unnumbered steps list. */
  const adviceCard = wrap.querySelector(".advice-card");
  out.advicePresent = !!adviceCard;
  out.adviceHiddenDefault = adviceCard
    ? adviceCard.hidden : null;
  const adviceBtn = wrap.querySelector(
    '[data-action="advice"]');
  if (adviceBtn && adviceCard) {
    adviceBtn.dispatchEvent(new window.MouseEvent("click",
      { bubbles: true }));
    out.adviceOpensOnTap = adviceCard.hidden === false;
    adviceBtn.dispatchEvent(new window.MouseEvent("click",
      { bubbles: true }));
    out.adviceClosesOnTap = adviceCard.hidden === true;
  }
  if (rowEl0) {
    const rcs = window.getComputedStyle(rowEl0);
    out.rowStyle = { gap: rcs.gap, columnGap: rcs.columnGap,
                     justify: rcs.justifyContent };
  }
  out.listStyle = ol
    ? window.getComputedStyle(ol).listStyleType : null;
  window.close();
  return out;
}
(async function () {
  const res = {};
  res.s1 = await scenario(payloads.s1);
  res.s2 = await scenario(payloads.s2);
  console.log(JSON.stringify(res));
  process.exit(0);
})();
"""

PAYLOADS = {
    "s1": {
        "ok": True, "question": "Solve x^2 - 5x + 6 = 0",
        "result": {"type": "Algebra", "op": "quadratic",
                   "answer": "x = 2, x = 3",
                   # Wave 25: mirror the REAL algebra payload —
                   # it carries a `latex` field holding the
                   # EQUATION (the old fixture omitted it).
                   "latex": "x^2 - 5x + 6 = 0",
                   "steps": [
                       "Write in standard form: x^2 - 5x + 6 = 0, "
                       "so a = 1, b = -5, c = 6",
                       "Discriminant D = b^2 - 4ac = 25 - 24 = 1",
                       "Quadratic formula: x = (-b +/- sqrt(D)) "
                       "/ (2a)",
                       "Solution: x = 2, x = 3"]},
        "explanation": "Pehle standard form me likho, phir "
                       "discriminant nikalo.",
        "advice": "Discriminant hamesha dhyaan se calculate karo.",
        "methods": [{"id": "factor", "label": "Factorisation",
                     "steps": ["Split the middle term: -5x = "
                               "-2x - 3x",
                               "Factor by grouping: (x - 2)(x - 3) "
                               "= 0"]}],
        "teach": [], "language_switched": False, "language": "en",
    },
    "s2": {
        "ok": True, "question": "What is 15 + 27?",
        "result": {"type": "Arithmetic", "op": "add",
                   "answer": "42",
                   "steps": ["15 + 20 = 35", "35 + 7 = 42"]},
        "explanation": "", "advice": "", "methods": [],
        "teach": [], "language_switched": False, "language": "en",
    },
}


def _node_modules_candidates():
    cands = []
    env = os.environ.get("GANITRA_NODE_MODULES")
    if env:
        cands.append(env)
    cands.append("/tmp/w23-jsdom/node_modules")
    cands.append(str(Path.home() / "workspace" / ".w24-scratch"
                     / "jsdom" / "node_modules"))
    return [p for p in cands if (Path(p) / "jsdom").is_dir()]


def test_jsdom_answer_sequence(client, tmp_path):
    node = shutil.which("node")
    if not node:
        pytest.skip("node unavailable")
    cands = _node_modules_candidates()
    if not cands:
        pytest.skip("jsdom unavailable")
    r = client.post("/signup", data={
        "name": "W24 Sequence Tester", "username": "w24.sequence",
        "email": "w24.sequence@example.test", "class": "10",
        "board": "CBSE", "goal": "Doctor", "hobby": "Cricket",
        "favourite": "Pizza", "password": "w24-sequence-pass",
        "confirm": "w24-sequence-pass"})
    assert r.status_code in (200, 302)
    page = client.get("/").get_data(as_text=True)
    page, n_in = re.subn(
        r'<link rel="stylesheet" href="[^"]*style\.css[^"]*" ?/>',
        lambda m: "<style>\n" + CSS + "\n</style>", page)
    assert n_in == 1
    (tmp_path / "page.html").write_text(page, encoding="utf-8")
    (tmp_path / "payloads.json").write_text(
        json.dumps(PAYLOADS), encoding="utf-8")
    (tmp_path / "driver.js").write_text(DRIVER_JS, encoding="utf-8")
    env = dict(os.environ)
    env["NODE_PATH"] = os.pathsep.join(cands)
    p = subprocess.run(
        [node, str(tmp_path / "driver.js"), str(tmp_path / "page.html"),
         str(tmp_path / "payloads.json")],
        capture_output=True, text=True, env=env)
    assert p.returncode == 0, (
        f"jsdom process exited {p.returncode}; "
        f"stdout={p.stdout!r}; stderr={p.stderr!r}")
    assert p.stdout.strip(), f"jsdom produced no output: {p.stderr!r}"
    out = json.loads(p.stdout.strip().splitlines()[-1])
    if out.get("skipped"):
        pytest.skip("jsdom unavailable")

    s1 = out["s1"]
    # The full sequence across the wrap: solve inside the
    # card, then the row + panels OUTSIDE/below it.
    # Wave 68: the explanation paragraph no longer renders
    # in the chat card at all (it restated the final
    # answer); the card is steps -> answer, opened by the
    # intro line when the server sends one (this fixture
    # sends none).
    assert s1["order"] == ["steps", "answer",
                           "actions", "advice", "methods"]
    assert s1["cardOrder"] == ["steps", "answer"]
    assert s1["rowInBubble"] is False
    assert s1["rowParentWrap"] is True
    assert "answer-wrap" in s1["wrapClass"]
    assert s1["firstChildClass"] == "steps-section"
    # Steps: open section, payload order, NO numbering UI.
    assert s1["detOpen"] is True
    assert "seq" not in s1["olClasses"]
    assert s1["listStyle"] == "none"
    # Wave 25: the trailing "Solution: ..." restatement is
    # dropped from the shown steps; the answer line holds it.
    assert s1["stepTexts"] == PAYLOADS["s1"]["result"]["steps"][:-1]
    # The answer line holds ONLY the answer.
    assert s1["answerText"] == "Answer: x = 2, x = 3"
    assert s1["answerHasStepText"] is False
    assert s1["answerHasAdvice"] is False
    assert s1["boxInBubble"] is False
    # Wave 122 (Suraj, 17 Nov 2026 — deliberate flip): the
    # plain-line rule above was superseded BY HIS APPROVAL
    # for SOLVED answers only: this fixture IS a solved
    # answer, so its line now wears the warm box (cream bg +
    # solid gold border). Non-solved cards keep the plain
    # line — test_wave122.py pins both sides.
    assert s1["answerStyle"]["bg"] == "rgb(253, 246, 224)"
    assert s1["answerStyle"]["border"] == "solid"
    # Current action row includes the reply action as well as
    # copy/listen/advice/methods; advice remains on-demand.
    assert s1["panelHidden"] is True
    assert s1["actions"] == ["copy", "listen", "reply", "advice",
                             "methods"]
    assert s1["advicePresent"] is True
    assert s1["adviceHiddenDefault"] is True
    assert s1["adviceOpensOnTap"] is True
    assert s1["adviceClosesOnTap"] is True
    # Borderless row, equal tap padding, tight cluster.
    assert len(s1["btnStyles"]) == 5
    for b in s1["btnStyles"]:
        assert b["pad"] == "13px 8px"
        assert b["bg"] == "rgba(0, 0, 0, 0)"
        assert b["border"] in ("none", "")
        assert b["labels"] is True
    assert s1["rowStyle"]["justify"] == "flex-start"
    assert s1["rowStyle"]["columnGap"] == "2px" \
        or "2px" in (s1["rowStyle"]["gap"] or "")
    assert s1["methodsDots"] == 3
    # Font scale: corrected sizes, computed live.
    # Wave 68: chat steps are a plain list at an explicit
    # 14px (the handwriting/notebook sizing no longer
    # applies in the chat flow).
    step_want = "14px"
    assert s1["fonts"]["step"] == step_want
    assert s1["fonts"]["answer"] == "14.5px"
    assert s1["fonts"]["summary"] == "12px"
    assert s1["fonts"]["composer"] == "13.5px"
    # Wave 120 pins: no steps heading (empty, hidden
    # summary), no play sign, speaker present, and the
    # Full Solution form inside the ••• panel, pointing
    # at /solve with this card's question.
    assert s1["summaryText"] == ""
    assert s1["summaryDisplay"] == "none"
    assert s1["teachBtnPresent"] is False
    assert s1["listenBtnPresent"] is True
    assert s1["fullFormInPanel"] is True
    assert "Full solution page" in s1["fullBtnText"]
    assert s1["fullHiddenQ"] == PAYLOADS["s1"]["question"]
    assert s1["formsOutsidePanel"] == 0

    s2 = out["s2"]
    # Wave 120: even a plain answer (no advice, no extra
    # methods) carries the ••• panel — it holds the Full
    # Solution item now.
    assert s2["order"] == ["steps", "answer", "actions",
                           "methods"]
    assert s2["cardOrder"] == ["steps", "answer"]
    assert s2["rowInBubble"] is False
    assert s2["actions"] == ["copy", "listen", "reply", "methods"]
    assert s2["advicePresent"] is False
    assert s2["panelHidden"] is True
    assert s2["teachBtnPresent"] is False
    assert s2["fullFormInPanel"] is True
    assert s2["formsOutsidePanel"] == 0
    # Solved and plain cards share the same approved borderless
    # action-button sizing; the previous 10px 2px expectation was
    # left over from an obsolete intermediate layout.
    assert len(s2["btnStyles"]) == 4
    assert all(b["pad"] == "13px 8px"
               and b["border"] in ("none", "")
               and b["bg"] == "rgba(0, 0, 0, 0)"
               for b in s2["btnStyles"])
