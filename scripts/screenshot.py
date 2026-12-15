#!/usr/bin/env python3
"""Capture desktop and mobile full-page screenshots of a local HTML file or URL.

Usage:
  python scripts/screenshot.py path/to/index.html [more files or URLs ...]
  python scripts/screenshot.py https://example.com --out shots/ --slices

Outputs, for each target:
  <name>-desktop.png   1440px wide, full page
  <name>-mobile.png    390px wide, full page (device scale 2)
With --slices, also writes viewport-height tiles (<name>-desktop-01.png, ...)
so long pages can be reviewed piece by piece.

Requires: pip install playwright && playwright install chromium
Optional: pip install pillow (needed for --slices and --compress)
"""
import argparse
import pathlib
import sys

DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}


def to_url(target: str) -> str:
    if target.startswith(("http://", "https://", "file://")):
        return target
    p = pathlib.Path(target).resolve()
    if not p.exists():
        sys.exit(f"Not found: {target}")
    return p.as_uri()


def name_for(target: str) -> str:
    if target.startswith(("http://", "https://")):
        host = target.split("//", 1)[1].split("/", 1)[0]
        return host.replace(":", "_")
    p = pathlib.Path(target)
    return p.parent.name if p.stem == "index" else p.stem


def scroll_through(page) -> None:
    page.evaluate(
        """async () => {
          const step = Math.max(300, window.innerHeight * 0.75);
          for (let y = 0; y < document.documentElement.scrollHeight; y += step) {
            window.scrollTo(0, y);
            await new Promise(r => setTimeout(r, 120));
          }
          window.scrollTo(0, 0);
        }"""
    )
    page.wait_for_timeout(600)


def shoot(browser, url: str, viewport: dict, path: pathlib.Path, mobile: bool) -> dict:
    ctx = browser.new_context(
        viewport=viewport,
        device_scale_factor=2 if mobile else 1,
        is_mobile=mobile,
        has_touch=mobile,
    )
    page = ctx.new_page()
    page.goto(url, wait_until="load", timeout=60000)
    try:
        page.evaluate("document.fonts && document.fonts.ready")
    except Exception:
        pass
    page.wait_for_timeout(800)
    scroll_through(page)
    overflow = page.evaluate(
        "document.documentElement.scrollWidth > document.documentElement.clientWidth + 1"
    )
    direction = page.evaluate("getComputedStyle(document.documentElement).direction")
    page.screenshot(path=str(path), full_page=True)
    ctx.close()
    return {"overflow": overflow, "dir": direction}


def slice_image(path: pathlib.Path, slice_h: int) -> None:
    try:
        from PIL import Image
    except ImportError:
        print("  --slices needs pillow: pip install pillow")
        return
    im = Image.open(path)
    w, h = im.size
    n = 0
    for top in range(0, h, slice_h):
        n += 1
        im.crop((0, top, w, min(h, top + slice_h))).save(
            path.with_name(f"{path.stem}-{n:02d}.png")
        )


def compress(path: pathlib.Path, max_kb: int) -> None:
    """Save a JPEG copy next to the PNG if the PNG is larger than max_kb."""
    if path.stat().st_size <= max_kb * 1024:
        return
    try:
        from PIL import Image
    except ImportError:
        print("  --compress needs pillow: pip install pillow")
        return
    im = Image.open(path).convert("RGB")
    for q in (85, 75, 65, 55):
        out = path.with_suffix(".jpg")
        im.save(out, "JPEG", quality=q, optimize=True, progressive=True)
        if out.stat().st_size <= max_kb * 1024:
            break


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("targets", nargs="+", help="HTML files or URLs")
    ap.add_argument("--out", default="screenshots", help="output folder (default: screenshots)")
    ap.add_argument("--slices", action="store_true", help="also write viewport-height tiles")
    ap.add_argument("--compress", action="store_true", help="also write a JPEG copy when PNG exceeds --max-kb")
    ap.add_argument("--max-kb", type=int, default=400)
    args = ap.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("Playwright missing. Run: pip install playwright && playwright install chromium")

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for t in args.targets:
            url, name = to_url(t), name_for(t)
            d = out / f"{name}-desktop.png"
            m = out / f"{name}-mobile.png"
            rd = shoot(browser, url, DESKTOP, d, mobile=False)
            rm = shoot(browser, url, MOBILE, m, mobile=True)
            print(f"{name}: desktop dir={rd['dir']} overflow={rd['overflow']} | mobile overflow={rm['overflow']}")
            if rm["overflow"]:
                print("  WARNING: horizontal overflow on mobile")
            if args.slices:
                slice_image(d, 1500)
                slice_image(m, 3000)
            if args.compress:
                compress(d, args.max_kb)
                compress(m, args.max_kb)
        browser.close()


if __name__ == "__main__":
    main()
