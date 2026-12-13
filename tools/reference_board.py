"""Reference board: put your candidate reference videos side by side and choose what to learn from each.

Usage:
  python tools/breakdown.py launch.mp4 --id 01 --creator "@handle" --title "v2 launch" --url https://…
  python tools/breakdown.py ad.mp4 --id 02 --creator "Studio" --url https://…
  python tools/reference_board.py --tone calm --duration 45
  python tools/reference_board.py --tone bold --duration 30 --storyboard STORYBOARD.md -o .references/board.html

Reads every .references/<id>/breakdown.json that tools/breakdown.py wrote and builds one local page:
each candidate's contact sheet, its shots drawn on a shared time scale, its rhythm numbers, a reading
against your brief (tone and length, from creative/tone-matrix.md) and against your storyboard's own
rhythm, and tick boxes for what you borrow. The page writes the REFERENCES.md rows and the credit line
for you. Nothing leaves your machine: the page loads no outside resource and your choices are kept in
the browser's local storage. Standard library only.
"""
import argparse, glob, html, json, os, re, statistics, sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))


def tone_rhythm():
    """Tone → the 'Speed & rhythm' cell of creative/tone-matrix.md, so the board quotes the kit, not itself."""
    out = {}
    try:
        text = open(os.path.join(HERE, "..", "creative", "tone-matrix.md"), encoding="utf-8").read()
    except OSError:
        return out
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        m = re.match(r"\*\*(.+?)\*\*$", cells[0]) if len(cells) > 2 else None
        if m:
            for name in m.group(1).lower().split("/"):
                out[name.strip()] = cells[1]
    return out


def ledger_rhythm(path):
    """Shot lengths from the first storyboard table with a transition_out column (templates/STORYBOARD.md)."""
    rows = [l for l in open(path, encoding="utf-8").read().splitlines() if l.strip().startswith("|")]
    head = None
    for i, l in enumerate(rows):
        cells = [c.strip().lower() for c in l.strip().strip("|").split("|")]
        if "transition_out" in cells and "dur" in cells:
            head, col = i, cells.index("dur")
            break
    if head is None:
        return None
    lens = []
    for l in rows[head + 2:]:
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cells) <= col:
            break
        m = re.match(r"^(\d+(?:\.\d+)?)\s*s?$", cells[col])
        if m:
            lens.append(float(m.group(1)))
    return lens or None


def numbers(lens, total):
    cuts = len(lens) - 1
    longest = max(range(len(lens)), key=lambda i: lens[i])
    return {"shots": len(lens), "per10": 10 * cuts / total if total else 0, "median": statistics.median(lens),
            "shortest": min(lens), "longest": lens[longest], "hold_at": sum(lens[:longest]) / total if total else 0}


def reading(ref, n, tone, rhythm, target, mine):
    """Plain sentences about how this reference sits against the brief. Each is (kind, text)."""
    out = []
    total, cuts = ref["duration"], ref["cuts"]
    first3 = sum(1 for t in cuts if t < 3)
    if n["shots"] <= 2 and total > 8:
        out.append(("warn", "Almost no hard cuts were found. This film probably moves by dissolves, whips or one camera move: "
                            "split it by hand before you trust the numbers."))
    if tone:
        per_s = n["per10"] / 10
        if tone in ("calm", "premium") and per_s > 1.5:
            out.append(("warn", f"Too fast for a {tone} film: {per_s:.1f} cuts per second, and the audit warns above 1.5."))
        elif tone == "calm" and n["median"] < 2:
            out.append(("warn", f"Its shots are shorter (median {n['median']:.1f} s) than calm's long holds of 2–4 s. Borrow its structure, not its pace."))
        elif tone == "urgent" and n["median"] > 1:
            out.append(("warn", f"Slower (median shot {n['median']:.1f} s) than urgent's 0.4–1 s shots. Its hook or its hold may still be worth studying."))
        elif tone in ("calm", "urgent"):
            out.append(("ok", f"Its pace fits a {tone} film (median shot {n['median']:.1f} s)."))
        if tone in rhythm:
            out.append(("info", f"The tone matrix asks a {tone} film for: {rhythm[tone]}."))
    if target:
        ratio = total / target
        if ratio > 1.25 or ratio < 0.8:
            out.append(("info", f"It runs {total:.0f} s and your film is {target:.0f} s. Borrow proportions (where the hold and the reveal sit), not timings."))
        else:
            out.append(("ok", f"About your length ({total:.0f} s against {target:.0f} s): its timings transfer almost directly."))
    if cuts:
        if first3 >= 3:
            out.append(("info", f"A fast hook: {first3} cuts in the first 3 s."))
        elif cuts[0] > 3:
            out.append(("info", f"It opens on one held shot; the first cut comes at {cuts[0]:.1f} s."))
    if n["shots"] > 2:
        out.append(("info", f"Its longest hold ({n['longest']:.1f} s) starts {n['hold_at'] * 100:.0f} % of the way in. "
                            "That is usually the moment the film wants you to read."))
    if mine:
        d = n["per10"] - mine["per10"]
        if abs(d) < 0.5:
            out.append(("ok", f"Its cutting rate matches your storyboard ({n['per10']:.1f} against {mine['per10']:.1f} cuts per 10 s)."))
        else:
            out.append(("info", f"It cuts {'faster' if d > 0 else 'slower'} than your storyboard: {n['per10']:.1f} against {mine['per10']:.1f} cuts per 10 s."))
    return out


PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reference board — saas-motion-kit</title>
<style>
:root{--ink:#0E1726;--muted:#5A6475;--paper:#ECEBE6;--card:#FBFAF7;--line:rgba(14,23,38,.14);--brand:#0B6E6E;--soft:#CFF1EE;--alert:#C8372D;--amber:#8A5B00;--ok:#1F7A45;
--sans:"Manrope","Segoe UI",system-ui,sans-serif;--mono:"JetBrains Mono",ui-monospace,Consolas,monospace}
*{box-sizing:border-box;margin:0}
body{background:var(--paper);color:var(--ink);font-family:var(--sans);padding:36px 40px 80px;line-height:1.5}
header,main,footer{max-width:1280px;margin:0 auto}
.kicker{font:600 12px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--brand)}
h1{font-size:40px;font-weight:700;letter-spacing:-.02em;margin:6px 0 10px}
.dek{max-width:820px;color:#33415C;font-size:16px}
.brief{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 6px}
.pill{font:500 12.5px var(--mono);background:var(--card);border:1px solid var(--line);border-radius:100px;padding:6px 12px}
.pill b{font-weight:600}
.rule{font-size:14px;color:#33415C;margin:14px 0 26px;max-width:820px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px 24px;margin-bottom:22px}
.card.picked{border-color:var(--brand);box-shadow:0 0 0 2px var(--soft)}
.top{display:flex;justify-content:space-between;gap:18px;align-items:flex-start;flex-wrap:wrap}
.id{font:600 12px var(--mono);color:var(--muted);letter-spacing:.1em}
h2{font-size:22px;font-weight:700;letter-spacing:-.01em;margin-top:2px}
.credit{font-size:14.5px;color:#33415C;margin-top:2px} .credit a{color:var(--brand);word-break:break-all}
.nocredit{color:var(--alert);font-weight:600}
.pick{display:inline-flex;align-items:center;gap:8px;font:600 14px var(--sans);border:1px solid var(--line);border-radius:100px;padding:8px 14px;background:#fff;cursor:pointer;user-select:none}
.pick input{width:16px;height:16px;accent-color:var(--brand)}
.sheet{display:block;width:100%;border-radius:8px;margin:16px 0 14px;border:1px solid var(--line);background:#fff}
.strip{position:relative;height:30px;background:#fff;border:1px solid var(--line);border-radius:6px;overflow:hidden}
.strip i{position:absolute;top:0;bottom:0;border-right:1.5px solid var(--card)}
.strip i.long{outline:2px solid var(--ink);outline-offset:-2px}
.strip u{position:absolute;top:0;bottom:0;width:0;border-left:1.5px dashed var(--alert)}
.axis{display:flex;justify-content:space-between;font:500 11px var(--mono);color:var(--muted);margin-top:4px}
.nums{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px;margin:16px 0 4px}
.num{background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px 12px}
.num span{display:block;font:500 11px var(--mono);color:var(--muted);letter-spacing:.04em}
.num b{font:700 20px var(--sans);font-variant-numeric:tabular-nums}
.two{display:grid;grid-template-columns:1.1fr 1fr;gap:22px;margin-top:16px} @media(max-width:900px){.two{grid-template-columns:1fr} body{padding:18px}}
h3{font:600 11.5px var(--mono);letter-spacing:.14em;color:var(--muted);margin-bottom:8px;text-transform:uppercase}
.read{list-style:none;padding:0;font-size:14.5px} .read li{padding:6px 0 6px 22px;position:relative;border-bottom:1px solid var(--line)} .read li:last-child{border:0}
.read li::before{content:"";position:absolute;left:2px;top:13px;width:9px;height:9px;border-radius:50%;background:var(--muted)}
.read li.ok::before{background:var(--ok)} .read li.warn::before{background:var(--alert)} .read li.warn{color:#5c1c17}
.borrow label{display:flex;gap:10px;align-items:flex-start;font-size:14.5px;padding:5px 0;cursor:pointer}
.borrow input[type=checkbox]{margin-top:3px;width:16px;height:16px;flex:none;accent-color:var(--brand)}
.borrow small{display:block;color:var(--muted);font-size:12.5px}
textarea,input[type=text]{width:100%;font:14px var(--sans);border:1px solid var(--line);border-radius:8px;padding:9px 11px;background:#fff;color:var(--ink);margin-top:8px}
textarea{min-height:64px;resize:vertical}
.out{background:var(--ink);color:#E9EEF5;border-radius:14px;padding:24px;margin-top:30px}
.out h2{color:#fff} .out p{color:#B8C3D4;font-size:14.5px;margin:4px 0 12px;max-width:760px}
pre{background:#0A111D;border:1px solid rgba(255,255,255,.12);border-radius:10px;padding:14px;font:13px/1.55 var(--mono);white-space:pre-wrap;word-break:break-word;color:#DDE5F0}
button{font:600 13.5px var(--sans);border:0;border-radius:100px;padding:9px 16px;background:var(--soft);color:var(--ink);cursor:pointer;margin:10px 8px 0 0}
.empty{background:var(--card);border:1px dashed var(--line);border-radius:14px;padding:26px;font-size:15px}
code{font:13px var(--mono);background:rgba(14,23,38,.07);padding:1px 5px;border-radius:4px}
footer{margin-top:26px;font-size:13px;color:var(--muted)}
</style>
</head>
<body>
<header>
  <div class="kicker">saas-motion-kit · reference board</div>
  <h1>Which film do you learn from, and what do you take?</h1>
  <p class="dek">Every candidate is drawn on the same time scale, so pace can be compared by eye. Pick the ones that serve your brief, tick what you borrow, and copy the credited rows at the bottom into <code>REFERENCES.md</code>.</p>
  <div class="brief" id="brief"></div>
  <p class="rule"><b>The rule:</b> borrow grammar (rhythm, structure, a transition type, a camera idea), never assets (their footage, music, characters, logos or copy), and credit every reference by name and link. The videos, their frames and this page stay on your machine.</p>
</header>
<main id="cards"></main>
<footer>Built by <code>tools/reference_board.py</code>. Only hard cuts are measured: dissolves, whips and fades are not cuts, and a cut between two similar dark shots can be missed (re-run breakdown.py with --threshold 0.05). Your ticks and notes are stored in this browser only.</footer>
<script>
const DATA = __DATA__;
const KEY = "saas-motion-kit:reference-board:" + location.pathname;
const BORROW = [
  ["rhythm", "Rhythm", "cuts per 10 s, how fast the first 3 s go, where the hold is"],
  ["structure", "Structure", "the order of hook, reveal, proof and CTA; where the surprise sits"],
  ["transition", "A transition type", "a match cut on a shape, a whip into a UI"],
  ["camera", "A camera idea", "an over-the-shoulder dive, a dolly-out reveal"]];
let state = {};
try { state = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} };
const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
const st = id => state[id] || (state[id] = { picked: false, borrow: {}, what: "", not: "their footage, music, characters, logos and copy" });
const fmt = (x, d) => Number(x).toFixed(d == null ? 1 : d);

const brief = document.getElementById("brief");
const pill = (k, v) => { const p = el("span", "pill"); p.append(el("b", null, k + " "), document.createTextNode(v)); brief.append(p); };
pill("candidates", String(DATA.refs.length));
if (DATA.tone) pill("tone", DATA.tone);
if (DATA.target) pill("your length", fmt(DATA.target, 0) + " s");
if (DATA.mine) pill("your storyboard", DATA.mine.shots + " shots · " + fmt(DATA.mine.per10) + " cuts per 10 s · median " + fmt(DATA.mine.median) + " s");
if (!DATA.tone && !DATA.target) pill("brief", "not given: run with --tone and --duration for a reading against your film");

const cards = document.getElementById("cards");
if (!DATA.refs.length) {
  const e = el("div", "empty");
  e.innerHTML = "No breakdowns found yet. Break each candidate down first:<br><br><code>python tools/breakdown.py video.mp4 --id 01 --creator \"@handle\" --url https://…</code><br><br>then build this page again.";
  cards.append(e);
}
for (const r of DATA.refs) {
  const s = st(r.id);
  const card = el("section", "card" + (s.picked ? " picked" : ""));
  const top = el("div", "top"), left = el("div");
  left.append(el("div", "id", "REF " + r.id), el("h2", null, r.title));
  const credit = el("div", "credit");
  if (r.creator) credit.append(document.createTextNode("by " + r.creator + (r.url ? " · " : "")));
  if (r.url && /^https?:\/\//i.test(r.url)) { const a = el("a", null, r.url); a.href = r.url; a.rel = "noopener noreferrer"; a.target = "_blank"; credit.append(a); }
  if (!r.creator || !r.url) credit.append(el("div", "nocredit", "No credit yet: it cannot go into REFERENCES.md without a creator and a link. Re-run breakdown.py with --creator and --url."));
  left.append(credit);
  const pick = el("label", "pick"), box = el("input"); box.type = "checkbox"; box.checked = s.picked;
  box.onchange = () => { s.picked = box.checked; card.classList.toggle("picked", s.picked); save(); render(); };
  pick.append(box, document.createTextNode("Learn from this one"));
  top.append(left, pick); card.append(top);

  if (r.sheet) { const img = el("img", "sheet"); img.src = r.sheet; img.alt = "One frame from each shot of reference " + r.id; img.loading = "lazy"; card.append(img); }

  const strip = el("div", "strip"); strip.style.width = (100 * r.duration / DATA.longest) + "%";
  const longest = Math.max(...r.shots.map(x => x[1]));
  r.shots.forEach((x, i) => { const b = el("i", x[1] === longest && r.shots.length > 2 ? "long" : "");
    b.style.left = (100 * x[0] / r.duration) + "%"; b.style.width = (100 * x[1] / r.duration) + "%";
    b.style.background = i % 2 ? "#9FD9D4" : "#0FA3A3"; b.title = "shot " + (i + 1) + " · " + fmt(x[0]) + " s · " + fmt(x[1], 2) + " s long"; strip.append(b); });
  if (r.duration > 3) { const m = el("u"); m.style.left = (100 * 3 / r.duration) + "%"; m.title = "the first 3 seconds end here"; strip.append(m); }
  const axis = el("div", "axis"); axis.style.width = strip.style.width; axis.append(el("span", null, "0 s"), el("span", null, fmt(r.duration) + " s"));
  card.append(strip, axis);

  const nums = el("div", "nums");
  [["length", fmt(r.duration) + " s"], ["shots", r.n.shots], ["cuts per 10 s", fmt(r.n.per10)], ["median shot", fmt(r.n.median, 2) + " s"],
   ["shortest", fmt(r.n.shortest, 2) + " s"], ["longest hold", fmt(r.n.longest, 2) + " s"], ["cuts in first 3 s", r.first3]]
    .forEach(([k, v]) => { const n = el("div", "num"); n.append(el("span", null, k), el("b", null, String(v))); nums.append(n); });
  card.append(nums);

  const two = el("div", "two"), a = el("div"), b = el("div", "borrow");
  a.append(el("h3", null, "Against your brief"));
  const ul = el("ul", "read"); r.reading.forEach(([kind, text]) => ul.append(el("li", kind, text)));
  if (!r.reading.length) ul.append(el("li", null, "Give --tone and --duration for a reading against your film."));
  a.append(ul);
  b.append(el("h3", null, "What you borrow"));
  for (const [k, name, hint] of BORROW) { const l = el("label"), c = el("input"); c.type = "checkbox"; c.checked = !!s.borrow[k];
    c.onchange = () => { s.borrow[k] = c.checked; save(); render(); };
    const t = el("span"); t.append(document.createTextNode(name), el("small", null, hint)); l.append(c, t); b.append(l); }
  const what = el("textarea"); what.placeholder = "In your words: what exactly? e.g. hook rhythm, 4 cuts in the first 2 s"; what.value = s.what;
  what.oninput = () => { s.what = what.value; save(); render(); };
  const not = el("input"); not.type = "text"; not.value = s.not; not.setAttribute("aria-label", "What you did not take");
  not.oninput = () => { s.not = not.value; save(); render(); };
  b.append(what, el("h3", null, "What you leave"), not); b.lastChild.previousSibling.style.marginTop = "14px";
  two.append(a, b); card.append(two); cards.append(card);
}

const out = el("section", "out");
out.append(el("h2", null, "For REFERENCES.md"), el("p", null, "One row per film you learn from. Put the file next to STORYBOARD.md, and write the ref: tag in the notes of every shot that borrows from that film. The variety audit fails when a ref: has no credited row."));
const pre = el("pre"), tags = el("pre"), credit = el("pre");
const copy = (label, node) => { const b = el("button", null, label); b.onclick = () => navigator.clipboard.writeText(node.textContent).then(() => { b.textContent = "Copied"; setTimeout(() => b.textContent = label, 1400); }); return b; };
out.append(pre, copy("Copy the rows", pre), el("p", null, "Ledger tags:"), tags, el("p", null, "Credit line for the post:"), credit, copy("Copy the credit line", credit));
document.querySelector("main").append(out);
const cell = t => String(t || "").replace(/\|/g, "/").replace(/\s+/g, " ").trim();
function render() {
  const picked = DATA.refs.filter(r => st(r.id).picked);
  if (!picked.length) { pre.textContent = "Tick “Learn from this one” on the films you choose."; tags.textContent = "—"; credit.textContent = "—"; return; }
  const rows = ["| id | creator | title | url | borrowed | not taken |", "|---|---|---|---|---|---|"];
  for (const r of picked) { const s = st(r.id);
    const kinds = BORROW.filter(([k]) => s.borrow[k]).map(([, n]) => n.toLowerCase());
    const borrowed = [kinds.join(", "), cell(s.what)].filter(Boolean).join(": ") || "TODO: what you borrowed";
    rows.push("| " + [r.id, cell(r.creator) || "TODO: who made it", cell(r.title), cell(r.url) || "TODO: link", borrowed, cell(s.not)].join(" | ") + " |"); }
  pre.textContent = rows.join("\n");
  tags.textContent = picked.map(r => "ref:" + r.id).join("   ");
  credit.textContent = "Inspired by " + picked.map(r => (cell(r.creator) || "TODO") + (r.url ? " (" + cell(r.url) + ")" : "")).join(" and ") + ". Made with saas-motion-kit.";
}
render();
</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--refs", default=".references", help="the folder tools/breakdown.py writes into (default .references)")
    ap.add_argument("--tone", default="", help="your film's lead tone, from creative/tone-matrix.md (calm, urgent, bold, premium, …)")
    ap.add_argument("--duration", type=float, default=0, help="your film's length in seconds")
    ap.add_argument("--storyboard", help="your STORYBOARD.md, to compare each reference's rhythm with your own ledger")
    ap.add_argument("-o", "--out", help="where to write the page (default <refs>/board.html)")
    a = ap.parse_args()

    rhythm = tone_rhythm()
    tone = a.tone.strip().lower()
    if tone and rhythm and tone not in rhythm:
        print(f"note: '{a.tone}' is not a tone in creative/tone-matrix.md ({', '.join(sorted(rhythm))}); no tone reading")
    mine = None
    if a.storyboard:
        if not os.path.isfile(a.storyboard):
            sys.exit(f"no such file: {a.storyboard}")
        lens = ledger_rhythm(a.storyboard)
        if lens:
            mine = numbers(lens, sum(lens))
        else:
            print(f"note: no ledger with numeric 'dur' values in {a.storyboard}; skipping the storyboard comparison")

    out = a.out or os.path.join(a.refs, "board.html")
    out_dir = os.path.dirname(os.path.abspath(out))
    refs, skipped = [], []
    for folder in sorted(glob.glob(os.path.join(a.refs, "*", ""))):
        f = os.path.join(folder, "breakdown.json")
        if not os.path.isfile(f):
            if os.path.isfile(os.path.join(folder, "breakdown.md")):
                skipped.append(os.path.basename(os.path.normpath(folder)))
            continue
        d = json.load(open(f, encoding="utf-8"))
        shots = [s for s in d.get("shots", []) if s[1] > 0]
        if not shots or not d.get("duration"):
            continue
        n = numbers([s[1] for s in shots], d["duration"])
        sheet = os.path.join(folder, "sheet.jpg")
        refs.append({
            "id": str(d.get("id", "")), "creator": d.get("creator", ""), "title": d.get("title", ""), "url": d.get("url", ""),
            "duration": d["duration"], "cuts": d.get("cuts", []), "shots": shots, "n": n,
            "first3": sum(1 for t in d.get("cuts", []) if t < 3),
            "sheet": os.path.relpath(sheet, out_dir).replace("\\", "/") if os.path.isfile(sheet) else "",
            "reading": reading(d, n, tone if tone in rhythm or not rhythm else "", rhythm, a.duration, mine),
        })
    data = {"refs": refs, "tone": tone, "target": a.duration, "mine": mine,
            "longest": max([r["duration"] for r in refs] or [1])}
    # "</" must not appear inside the inline script, whatever a title or creator contains
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    os.makedirs(out_dir, exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write(PAGE.replace("__DATA__", payload))

    for name in skipped:
        print(f"note: {name} has no breakdown.json (made by an older breakdown.py); run breakdown.py on it again to add it")
    for r in refs:
        warn = sum(1 for k, _ in r["reading"] if k == "warn")
        print(f"  {r['id']} · {r['title']} · {r['duration']:.1f} s · {r['n']['shots']} shots · {r['n']['per10']:.1f} cuts per 10 s"
              + (f" · {warn} warning{'s' if warn > 1 else ''}" if warn else ""))
    print(f"wrote {out} with {len(refs)} reference{'s' if len(refs) != 1 else ''}. Open it in a browser.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
