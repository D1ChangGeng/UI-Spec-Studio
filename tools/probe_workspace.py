#!/usr/bin/env python3
"""Measure the effect of hiding parts of an existing study, including an excessive removal."""
from __future__ import annotations

import argparse
from functools import partial
import hashlib
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import threading

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "examples/product-intent"
QUESTION = "这个方案在冬季高峰时段表现如何？"
VARIANTS = {"original": "", "less-copy": ".direction > div:first-child", "lost-mode": ".direction"}
CONTROLS = {"message": ".message.user", "thread": "#thread", "mode": ".direction fieldset",
            "entry": "#composer", "stop": "#stop"}


def sample(browser, origin, output, width, height, name, selector):
    page = browser.new_page(viewport={"width": width, "height": height}, locale="zh-CN",
                            device_scale_factor=1)
    try:
        page.goto(origin)
        if selector:
            page.add_style_tag(content=selector + " { display: none !important }")
        page.locator(".testbar summary").click()
        page.locator("#response").select_option("slow")
        page.locator(".testbar summary").click()
        page.locator("#question").fill(QUESTION)
        page.locator("#send").press("Enter")
        page.wait_for_timeout(420)  # Deliberate wall-clock sample inside the simulated wait.
        row = dict(width=width, height=height, variant=name, suppressed=selector,
                   focusPending=page.evaluate("document.activeElement.id"),
                   progress=page.get_by_role("progressbar").count())
        for key, control in CONTROLS.items():
            rect = page.locator(control).bounding_box()
            row[key] = {k: round(v, 2) for k, v in rect.items()} if rect else None
        if row["progress"] != 1 or row["stop"] is None:
            raise RuntimeError("Missed the pending state. Check fixture timing and repeat the trial.")
        page.screenshot(path=output / f"{name}-{width}.png")
        page.locator("#stop").press("Enter")
        row.update(focusAfterStop=page.evaluate("document.activeElement.id"),
                   draftRetained=page.locator("#question").input_value() == QUESTION)
        return row
    finally:
        page.close()


def main():
    from playwright.sync_api import sync_playwright

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path, help="New folder for this run")
    parser.add_argument("--browser-path", help="Optional Chromium executable")
    args = parser.parse_args()
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=False)
    result = {
        "fixture": FIXTURE.relative_to(ROOT).as_posix(),
        "inputs": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(FIXTURE.iterdir())
                   if p.suffix in {".html", ".js", ".css"}},
        "locale": "zh-CN", "question": QUESTION,
        "scope": "CSS isolation trial in an authored example. Sample at approximately 420 ms after "
                 "Enter with delayed response. Measured geometry in CSS pixels, not usability or an "
                 "approved redesign. The last variant deliberately suppresses a required control.",
        "rows": [],
    }
    handler = partial(SimpleHTTPRequestHandler, directory=str(FIXTURE))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch(executable_path=args.browser_path, headless=True)
                result["chromium"] = browser.version
                origin = f"http://127.0.0.1:{server.server_port}/"
                for width, height in [(390, 844), (1280, 720)]:
                    for name, selector in VARIANTS.items():
                        result["rows"].append(sample(browser, origin, out, width, height, name, selector))
                browser.close()
        finally:
            server.shutdown()
            thread.join()
    (out / "geometry.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                                       encoding="utf-8")


if __name__ == "__main__":
    main()
