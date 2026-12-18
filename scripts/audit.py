#!/usr/bin/env python3
"""Numeric quality audit for a generated page (see references/quality-gates.md).

Usage:
  python scripts/audit.py path/to/index.html [more files or URLs ...]
  python scripts/audit.py page.html --json out.json --tier 2

Every check has an id (G1..G20), a numeric threshold, and a status:
  PASS  within threshold
  FAIL  outside threshold (exit code 1)
  WARN  heuristic check that needs a human look (never fails the run)
  SKIP  not applicable (for example no canvas on the page)

Thresholds below are the single source of truth; references/quality-gates.md
mirrors them. Change both together.

Requires: pip install playwright (uses the installed Chromium; set
CHROMIUM_PATH to point at a specific binary).
"""
import argparse
import json
import os
import pathlib
import sys

# ---- thresholds (mirror references/quality-gates.md) -----------------------
T = {
    "contrast_normal": 4.5,      # WCAG AA, body text
    "contrast_large": 3.0,       # >= 24px, or >= 18.66px and weight >= 700
    "max_chromatic_hues": 2,     # accent + one optional second hue
    "max_font_sizes": 8,         # distinct computed font-size values (desktop)
    "max_font_families": 3,      # first family of each stack (sans, display, mono)
    "max_radius_values": 4,      # distinct border-radius values, excluding 0 and pills
    "max_canvas": 2,             # decorative canvases
    "max_gradient_text": 1,      # elements using background-clip:text, inside <h1>
    "glow_blur_px": 24,          # colored box-shadow with blur >= this is "glow"
    "css_blur_px": 40,           # filter: blur(>= this) on any element
    "min_touch_px": 40,          # mobile height of non-inline links and buttons
    "max_hero_buttons": 2,       # buttons/links styled as buttons in first viewport, outside header
    "max_transition_ms": 600,    # any single transition duration
}
# transition properties allowed for one-shot hover/focus state changes
STATE_PROPS = {"color", "background-color", "border-color", "opacity", "transform",
               "box-shadow", "outline-color", "text-decoration-color", "fill", "stroke",
               "visibility"}
# properties allowed inside @keyframes (continuous / scroll / entrance loops)
KEYFRAME_PROPS = {"transform", "opacity", "translate", "rotate", "scale", "offset",
                  "offset-distance"}

DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}

PAGE_JS = r"""
(T) => {
  const out = {};
  const px = (v) => parseFloat(v) || 0;
  const parse = (c) => {
    const m = c.match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
    return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
  };
  const over = (top, bot) => {
    const a = top.a + bot.a * (1 - top.a);
    if (a === 0) return { r: 0, g: 0, b: 0, a: 0 };
    const f = (t, b) => (t * top.a + b * bot.a * (1 - top.a)) / a;
    return { r: f(top.r, bot.r), g: f(top.g, bot.g), b: f(top.b, bot.b), a };
  };
  const lum = (c) => {
    const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b);
  };
  const ratio = (a, b) => {
    const l1 = lum(a), l2 = lum(b);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  };
  const hsl = (c) => {
    const r = c.r / 255, g = c.g / 255, b = c.b / 255;
    const mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn;
    const l = (mx + mn) / 2;
    if (d === 0) return { h: 0, s: 0, l };
    const s = d / (1 - Math.abs(2 * l - 1));
    let h;
    if (mx === r) h = ((g - b) / d) % 6; else if (mx === g) h = (b - r) / d + 2; else h = (r - g) / d + 4;
    return { h: (h * 60 + 360) % 360, s, l };
  };
  const visible = (el) => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };
  const effOpacity = (el) => {
    let o = 1;
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) o *= parseFloat(getComputedStyle(e).opacity);
    return o;
  };
  const bgOf = (el) => {
    // returns {color} or null when the backdrop is an image/gradient/canvas (unknown)
    let acc = { r: 0, g: 0, b: 0, a: 0 };
    const stack = [];
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (cs.backgroundImage !== 'none') return null;
      const c = parse(cs.backgroundColor);
      if (c && c.a > 0) { stack.push(c); if (c.a === 1) break; }
    }
    let base = { r: 255, g: 255, b: 255, a: 1 };
    for (let i = stack.length - 1; i >= 0; i--) base = over(stack[i], base);
    return base;
  };

  const all = Array.from(document.querySelectorAll('body *'));
  const textEls = all.filter((el) => {
    if (!visible(el) || el.closest('[aria-hidden="true"], script, style, noscript, svg')) return false;
    return Array.from(el.childNodes).some((n) => n.nodeType === 3 && n.textContent.trim().length > 0);
  });

  // G3 contrast
  const lowContrast = [];
  let checked = 0, unknown = 0;
  for (const el of textEls) {
    const cs = getComputedStyle(el);
    const fgRaw = parse(cs.color);
    if (!fgRaw) continue;
    const bg = bgOf(el);
    if (!bg) { unknown++; continue; }
    const op = effOpacity(el);
    const fg = over({ ...fgRaw, a: fgRaw.a * op }, bg);
    const size = px(cs.fontSize), w = parseInt(cs.fontWeight, 10) || 400;
    const large = size >= 24 || (size >= 18.66 && w >= 700);
    const need = large ? T.contrast_large : T.contrast_normal;
    const r = ratio({ ...fg, a: 1 }, bg);
    checked++;
    if (r < need) lowContrast.push({ text: el.textContent.trim().slice(0, 40), ratio: +r.toFixed(2), need, tag: el.tagName.toLowerCase() });
  }
  out.contrast = { checked, unknown, failures: lowContrast.length, samples: lowContrast.slice(0, 5) };

  // G4 chromatic hues (text, background, border colors of visible elements)
  const hues = new Map();
  const note = (cStr) => {
    const c = parse(cStr);
    if (!c || c.a < 0.5) return;
    const h = hsl(c);
    if (h.s < 0.25 || h.l < 0.08 || h.l > 0.94) return; // neutral or near black/white
    const bucket = Math.round(h.h / 40) % 9;
    hues.set(bucket, (hues.get(bucket) || 0) + 1);
  };
  for (const el of all) {
    if (!visible(el) || el.closest('svg, canvas, img')) continue;
    const cs = getComputedStyle(el);
    note(cs.color); note(cs.backgroundColor); note(cs.borderTopColor);
  }
  // ignore buckets that appear on fewer than 3 elements (anti-aliasing, one-off marks)
  out.hues = Array.from(hues.entries()).filter(([, n]) => n >= 3).map(([b, n]) => ({ hueDeg: b * 40, count: n }));

  // G5 font sizes, G6 font families
  const sizes = new Set(), fams = new Set();
  for (const el of textEls) {
    const cs = getComputedStyle(el);
    sizes.add(Math.round(px(cs.fontSize)));
    fams.add(cs.fontFamily.split(',')[0].replace(/["']/g, '').trim().toLowerCase());
  }
  out.fontSizes = Array.from(sizes).sort((a, b) => a - b);
  out.fontFamilies = Array.from(fams);

  // G7 radii
  const radii = new Set();
  for (const el of all) {
    if (!visible(el)) continue;
    const r = getComputedStyle(el).borderTopLeftRadius;
    if (!r || r === '0px') continue;
    if (r.includes('%')) continue;
    const v = Math.round(px(r));
    if (v >= 999 || v === 0) continue;
    const box = el.getBoundingClientRect();
    if (v >= Math.min(box.width, box.height) / 2 - 1) continue; // pill/circle
    radii.add(v);
  }
  out.radii = Array.from(radii).sort((a, b) => a - b);

  // G8 emoji
  const emojiRe = /[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\u{FE0F}]/u;
  const emojiHits = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walker.nextNode())) {
    if (n.parentElement && n.parentElement.closest('script, style')) continue;
    const t = n.textContent;
    const m = t.match(emojiRe);
    if (m) emojiHits.push(t.trim().slice(0, 30));
  }
  out.emoji = emojiHits.slice(0, 5);
  out.emojiCount = emojiHits.length;

  // G9 gradient text
  const gradText = all.filter((el) => {
    const cs = getComputedStyle(el);
    const clip = cs.webkitBackgroundClip || cs.backgroundClip;
    return clip === 'text' && cs.backgroundImage !== 'none' && visible(el);
  });
  out.gradientText = { count: gradText.length, insideH1: gradText.every((e) => e.closest('h1')) };

  // G10 glow
  let glow = 0, cssBlur = 0;
  for (const el of all) {
    if (!visible(el)) continue;
    const cs = getComputedStyle(el);
    if (cs.boxShadow && cs.boxShadow !== 'none') {
      const shadows = cs.boxShadow.match(/rgba?\([^)]+\)[^,]*/g) || [];
      for (const s of shadows) {
        const colMatch = s.match(/rgba?\([^)]+\)/);
        const col = parse(colMatch[0]);
        const nums = s.replace(colMatch[0], '').trim().split(/\s+/).map(parseFloat);
        const blur = nums[2] || 0;
        const h = col ? hsl(col) : { s: 0 };
        if (col && col.a > 0.12 && h.s > 0.35 && blur >= T.glow_blur_px) glow++;
      }
    }
    const f = cs.filter;
    const bm = f && f.match(/blur\(([\d.]+)px\)/);
    if (bm && parseFloat(bm[1]) >= T.css_blur_px) cssBlur++;
  }
  out.glow = glow; out.cssBlur = cssBlur;

  // G11 canvases
  out.canvas = document.querySelectorAll('canvas').length;
  out.canvasPointerBlocking = Array.from(document.querySelectorAll('canvas'))
    .filter((c) => getComputedStyle(c).pointerEvents !== 'none').length;

  // G12 hero buttons (first viewport, outside header/nav)
  const heroBtns = all.filter((el) => {
    if (!(el.matches('a, button')) || !visible(el) || el.closest('header, nav')) return false;
    const r = el.getBoundingClientRect();
    if (r.top > window.innerHeight) return false;
    const cs = getComputedStyle(el);
    const boxed = parse(cs.backgroundColor).a > 0 || px(cs.borderTopWidth) > 0;
    return el.tagName === 'BUTTON' || (boxed && cs.display !== 'inline');
  });
  out.heroButtons = heroBtns.length;

  // G13 touch targets
  const small = all.filter((el) => {
    if (!el.matches('a, button, [role="button"], input, select, textarea') || !visible(el)) return false;
    const cs = getComputedStyle(el);
    if (cs.display === 'inline') return false;
    const r = el.getBoundingClientRect();
    if (r.bottom <= 0 || r.right <= 0 || r.left >= innerWidth || r.top < -r.height) return false; // off-screen skip links
    return r.height < T.min_touch_px;
  }).map((e) => (e.textContent || e.name || e.tagName).trim().slice(0, 24));
  out.smallTargets = small.length; out.smallTargetSamples = small.slice(0, 5);

  // G1b overflow
  out.overflow = document.documentElement.scrollWidth > document.documentElement.clientWidth + 1;

  // G14 document language/direction, body overflow
  out.htmlLang = document.documentElement.lang || '';
  out.htmlDir = document.documentElement.dir || '';
  out.bodyOverflowX = getComputedStyle(document.body).overflowX;
  out.htmlOverflowX = getComputedStyle(document.documentElement).overflowX;

  // G15 Latin runs outside <bdi>/<code> inside Arabic text nodes
  const arRe = /[\u0600-\u06FF]/, laRe = /[A-Za-z]{2,}/;
  const bidiHits = [];
  const w2 = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let m2;
  while ((m2 = w2.nextNode())) {
    const t = m2.textContent;
    if (!arRe.test(t) || !laRe.test(t)) continue;
    const p = m2.parentElement;
    if (!p || p.closest('script, style, bdi, code, pre, [dir="ltr"]')) continue;
    bidiHits.push(t.trim().slice(0, 40));
  }
  out.bidi = bidiHits.slice(0, 5); out.bidiCount = bidiHits.length;

  // G16/G17 transitions on layout properties, long durations (computed)
  const badTransitions = new Set();
  let maxMs = 0;
  for (const el of all) {
    const cs = getComputedStyle(el);
    const props = cs.transitionProperty.split(',').map((s) => s.trim());
    const durs = cs.transitionDuration.split(',').map((s) => parseFloat(s) * (s.includes('ms') ? 1 : 1000));
    props.forEach((p, i) => {
      const d = durs[i % durs.length];
      if (!d) return;
      maxMs = Math.max(maxMs, d);
      if (p === 'all' || !STATE.has(p)) badTransitions.add(p);
    });
  }
  out.badTransitions = Array.from(badTransitions); out.maxTransitionMs = maxMs;
  return out;
}
""".replace("STATE.has", "window.__STATE.has")

CSS_JS = r"""
() => {
  // @keyframes property audit and reduced-motion presence (CSSOM; same-origin/inline only)
  const kf = {}, rm = { present: false };
  let hasAnimation = false, readable = 0, blocked = 0;
  const walk = (rules) => {
    for (const r of rules) {
      if (r.type === CSSRule.KEYFRAMES_RULE) {
        const props = new Set();
        for (const k of r.cssRules) for (let i = 0; i < k.style.length; i++) props.add(k.style[i]);
        kf[r.name] = Array.from(props);
      } else if (r.type === CSSRule.MEDIA_RULE) {
        if (/prefers-reduced-motion\s*:\s*reduce/.test(r.conditionText || r.media.mediaText)) rm.present = true;
        walk(r.cssRules);
      } else if (r.cssRules) { walk(r.cssRules); }
      if (r.style && r.style.animationName && r.style.animationName !== 'none') hasAnimation = true;
    }
  };
  const blockedHrefs = [];
  for (const s of document.styleSheets) {
    try { walk(s.cssRules); readable++; } catch (e) { if (!/fonts\.googleapis\.com/.test(s.href || '')) blockedHrefs.push(s.href); }
  }
  blocked = blockedHrefs.length;
  const scripts = Array.from(document.scripts).map((s) => s.textContent || '').join('\n');
  return { keyframes: kf, reducedMotion: rm.present, hasAnimation, readable, blocked, scripts };
}
"""


def to_url(target: str) -> str:
    if target.startswith(("http://", "https://", "file://")):
        return target
    p = pathlib.Path(target).resolve()
    if not p.exists():
        sys.exit(f"Not found: {target}")
    return p.as_uri()


def run_page(browser, url, viewport, mobile):
    ctx = browser.new_context(viewport=viewport, device_scale_factor=1, is_mobile=mobile, has_touch=mobile)
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: errors.append(f"requestfailed: {r.url[:80]}"))
    page.goto(url, wait_until="load", timeout=60000)
    page.add_init_script("window.__STATE = new Set(%s)" % json.dumps(sorted(STATE_PROPS)))
    page.evaluate("window.__STATE = new Set(%s)" % json.dumps(sorted(STATE_PROPS)))
    page.wait_for_timeout(600)
    page.evaluate(
        """async () => { const s = Math.max(300, innerHeight*0.75);
          for (let y=0; y<document.documentElement.scrollHeight; y+=s){scrollTo(0,y);
          await new Promise(r=>setTimeout(r,120));} scrollTo(0,0); }"""
    )
    page.wait_for_timeout(700)
    data = page.evaluate(PAGE_JS, T)
    css = page.evaluate(CSS_JS)
    ctx.close()
    return data, css, errors


def verdict(ok, warn=False):
    return "PASS" if ok else ("WARN" if warn else "FAIL")


def audit(browser, target, tier=None):
    url = to_url(target)
    d, css, errs_d = run_page(browser, url, DESKTOP, False)
    m, _, errs_m = run_page(browser, url, MOBILE, True)
    rows = []

    def add(cid, rule, value, status):
        rows.append({"id": cid, "rule": rule, "value": value, "status": status})

    errs = sorted(set(errs_d + errs_m))
    add("G1", "console errors = 0", len(errs), verdict(not errs))
    add("G2", "no horizontal overflow at 1440 and 390", {"1440": d["overflow"], "390": m["overflow"]},
        verdict(not d["overflow"] and not m["overflow"]))
    c = d["contrast"]
    add("G3", f"text contrast >= {T['contrast_normal']}:1 (>= {T['contrast_large']}:1 large)",
        f"{c['failures']} failing of {c['checked']} checked ({c['unknown']} on images/gradients skipped)",
        verdict(c["failures"] == 0))
    add("G4", f"chromatic hue families <= {T['max_chromatic_hues']}", d["hues"],
        verdict(len(d["hues"]) <= T["max_chromatic_hues"]))
    add("G5", f"distinct font sizes <= {T['max_font_sizes']}", d["fontSizes"],
        verdict(len(d["fontSizes"]) <= T["max_font_sizes"]))
    add("G6", f"font families <= {T['max_font_families']}", d["fontFamilies"],
        verdict(len(d["fontFamilies"]) <= T["max_font_families"]))
    add("G7", f"distinct corner radii <= {T['max_radius_values']} (pills excluded)", d["radii"],
        verdict(len(d["radii"]) <= T["max_radius_values"]))
    add("G8", "emoji characters = 0", d["emoji"] or 0, verdict(d["emojiCount"] == 0))
    gt = d["gradientText"]
    add("G9", f"gradient text <= {T['max_gradient_text']}, inside <h1>", gt,
        verdict(gt["count"] <= T["max_gradient_text"] and (gt["count"] == 0 or gt["insideH1"])))
    add("G10", f"colored glow (blur >= {T['glow_blur_px']}px) = 0, css blur >= {T['css_blur_px']}px = 0",
        {"glow": d["glow"], "cssBlur": d["cssBlur"]}, verdict(d["glow"] == 0 and d["cssBlur"] == 0))
    add("G11", f"canvas <= {T['max_canvas']} and all pointer-events:none",
        {"canvas": d["canvas"], "pointerBlocking": d["canvasPointerBlocking"]},
        verdict(d["canvas"] <= T["max_canvas"] and d["canvasPointerBlocking"] == 0))
    add("G12", f"buttons in first viewport <= {T['max_hero_buttons']} (heuristic)", d["heroButtons"],
        verdict(d["heroButtons"] <= T["max_hero_buttons"], warn=True))
    add("G13", f"mobile touch targets >= {T['min_touch_px']}px tall", {"count": m["smallTargets"], "samples": m["smallTargetSamples"]},
        verdict(m["smallTargets"] == 0))
    ar = d["htmlLang"].startswith("ar")
    if ar:
        add("G14", 'lang="ar" has dir="rtl"; Latin runs wrapped in <bdi dir="ltr">',
            {"dir": d["htmlDir"], "bareLatinRuns": d["bidiCount"], "samples": d["bidi"]},
            verdict(d["htmlDir"] == "rtl" and d["bidiCount"] == 0))
    else:
        add("G14", "RTL checks", "page is not lang=ar", "SKIP")
    add("G15", "body overflow-x is clip (not hidden/scroll/auto); html not hidden",
        {"body": d["bodyOverflowX"], "html": d["htmlOverflowX"]},
        verdict(d["bodyOverflowX"] == "clip" and d["htmlOverflowX"] in ("visible", "clip")))
    add("G16", f"transitions only on state properties, each <= {T['max_transition_ms']}ms",
        {"disallowed": d["badTransitions"], "maxMs": d["maxTransitionMs"]},
        verdict(not d["badTransitions"] and d["maxTransitionMs"] <= T["max_transition_ms"]))
    bad_kf = {n: [p for p in props if p not in KEYFRAME_PROPS] for n, props in css["keyframes"].items()}
    bad_kf = {n: p for n, p in bad_kf.items() if p}
    add("G17", "@keyframes animate only transform/opacity", bad_kf or "ok", verdict(not bad_kf))
    uses_motion = css["hasAnimation"] or bool(css["keyframes"]) or d["maxTransitionMs"] > 0 or d["canvas"] > 0
    add("G18", "prefers-reduced-motion: reduce is handled when any motion exists",
        {"cssRule": css["reducedMotion"], "inScript": "prefers-reduced-motion" in css["scripts"]},
        verdict((not uses_motion) or css["reducedMotion"] or "prefers-reduced-motion" in css["scripts"]))
    js = css["scripts"]
    if "pointermove" in js or "mousemove" in js:
        gated = "(hover: hover) and (pointer: fine)" in js
        add("G19", "pointer-tracking JS gated by (hover: hover) and (pointer: fine)", gated, verdict(gated))
    else:
        add("G19", "pointer-tracking JS gated", "no pointer listeners", "SKIP")
    if "getContext" in js:
        ok = "devicePixelRatio" in js and "Math.min" in js
        add("G20", "canvas devicePixelRatio capped at 2", ok, verdict(ok))
    else:
        add("G20", "canvas devicePixelRatio capped at 2", "no canvas script", "SKIP")
    if css["blocked"]:
        add("G17b", "external stylesheets unreadable by CSSOM", css["blocked"], "WARN")
    return {"target": target, "errors": errs[:5], "rows": rows}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("targets", nargs="+")
    ap.add_argument("--json", help="write full results to this file")
    args = ap.parse_args()
    from playwright.sync_api import sync_playwright

    exe = os.environ.get("CHROMIUM_PATH") or ("/opt/pw-browsers/chromium" if os.path.exists("/opt/pw-browsers/chromium") else None)
    results, failed = [], 0
    with sync_playwright() as p:
        launch = {"args": ["--no-sandbox"]}
        if exe:
            launch["executable_path"] = exe
        browser = p.chromium.launch(**launch)
        for t in args.targets:
            r = audit(browser, t)
            results.append(r)
            print(f"\n== {t}")
            for row in r["rows"]:
                v = row["value"]
                v = json.dumps(v, ensure_ascii=False) if not isinstance(v, (str, int, float, bool)) else v
                print(f"  {row['status']:<4} {row['id']:<4} {row['rule']}  ->  {str(v)[:110]}")
            n_fail = sum(1 for x in r["rows"] if x["status"] == "FAIL")
            n_warn = sum(1 for x in r["rows"] if x["status"] == "WARN")
            n_pass = sum(1 for x in r["rows"] if x["status"] == "PASS")
            print(f"  -> {n_pass} pass, {n_fail} fail, {n_warn} warn")
            failed += n_fail
        browser.close()
    if args.json:
        pathlib.Path(args.json).write_text(json.dumps(results, ensure_ascii=False, indent=2))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
