"""Render stage.html to stills or to PNG frames with Playwright (Chromium).

Usage (from this work folder):
    python render.py stills 1.0 6.6 9.5     -> stills/t_06.60.png ...
    python render.py frames                 -> frames/f_00000.png ... (21.6 s at 30 fps)
The stage reads shots/ and assets/ next to it. Nothing goes to the internet.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
FPS = 30
DURATION = 21.6


def main():
    mode = sys.argv[1]
    boxes = (HERE / "shots" / "boxes.json").read_text(encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1080})
        # Block all network. The stage uses only local files.
        page.route("http*://**", lambda route: route.abort())
        page.add_init_script(f"window.BOXES = {boxes};")
        page.goto((HERE / "stage.html").as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_function("[...document.images].every(i => i.complete && i.naturalWidth > 0)")
        if mode == "stills":
            out = HERE / "stills"
            out.mkdir(exist_ok=True)
            for t in map(float, sys.argv[2:]):
                page.evaluate(f"renderFrame({t})")
                page.screenshot(path=str(out / f"t_{t:05.2f}.png"))
        else:
            out = HERE / "frames"
            out.mkdir(exist_ok=True)
            for i in range(round(DURATION * FPS)):
                page.evaluate(f"renderFrame({i / FPS})")
                page.screenshot(path=str(out / f"f_{i:05d}.png"))
        browser.close()


if __name__ == "__main__":
    main()
