#!/usr/bin/env python3
"""Compare return paths in the unmodified, locally served product-intent specimen."""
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
MARKERS = {"A": "供热笔记 A · 核对冬季峰值。", "B": "储能笔记 B · 比较放电时长。"}
CASES = ("single", "second", "same-title")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def observe(browser, origin, out, width, height, case):
    # Independent storage for each journey. Interact only with the visible study controls.
    context = browser.new_context(viewport={"width": width, "height": height},
                                  locale="zh-CN", device_scale_factor=1)
    try:
        page = context.new_page()
        page.set_default_timeout(5000)
        page.goto(origin)
        documents = page.locator("input[value=documents]")
        documents.check()
        rows = page.locator("[data-doc]")
        labels = {key: rows.nth(i).locator("strong").inner_text() for i, key in enumerate(MARKERS)}
        title = page.locator("#note-title")
        body = page.locator("#note-body")
        events = []

        def read(action, key, capture=False):
            event = dict(action=action, row=key, title=title.input_value(), body=body.input_value(),
                         status=page.locator("#save-status").inner_text(),
                         focus=page.evaluate("document.activeElement.id"))
            current = page.locator("[data-topic].active:visible")
            event["activeSidebar"] = current.all_inner_texts()
            if action == "after-tabs":
                inspect_view(event)
            if capture:
                path = out / f"{case}-{key}-{width}.png"
                page.evaluate("document.fonts.ready")
                page.evaluate("""() => Promise.all(document.getAnimations()
                    .filter(a => Number.isFinite(a.effect.getComputedTiming().endTime))
                    .map(a => a.finished.catch(() => {})))""")
                page.screenshot(path=path)
                event.update(image=path.name, sha256=digest(path))
                inspect_view(event)
            events.append(event)

        def inspect_view(event):
            for name in ("main", "create-note", "note-title", "note-body", "save-note"):
                rect = page.locator("#" + name).bounding_box()
                event[name] = {k: round(v, 2) for k, v in rect.items()} if rect else None

        def open_row(key):
            rows.filter(has_text=labels[key]).press("Enter")
            title.wait_for(state="visible")

        def go_back():
            page.locator("#back").press("Enter")
            rows.first.wait_for(state="visible")
            events.append(dict(action="back", focus=page.evaluate(
                "document.activeElement.id || document.activeElement.dataset.doc || document.activeElement.tagName")))

        def save(key):
            open_row(key)
            if case == "same-title":
                title.fill(labels["B"])
            body.fill(MARKERS[key])
            page.locator("#save-note").press("Enter")
            read("save", key)

        save("A")
        if case == "second":
            go_back()
            save("B")
        page.reload()
        documents.check()
        events.append(dict(action="reload", labels=rows.locator("strong").all_inner_texts()))
        # The last edited item alone is the control for whether reload succeeded.
        for key in (("B", "A") if case == "second" else ("A", "B")):
            open_row(key)
            read("reopen", key, capture=key == "A" or case == "same-title")
            if case == "single" and key == "A":
                # Measure the initial editor and follow the next two keyboard stops.
                page.keyboard.press("Tab")
                events.append(dict(action="tab", focus=page.evaluate("document.activeElement.id")))
                page.keyboard.press("Tab")
                read("after-tabs", key)
            go_back()
        return dict(case=case, width=width, height=height, labels=labels, events=events)
    finally:
        context.close()


def main():
    from playwright.sync_api import sync_playwright

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True, help="New folder for this run")
    parser.add_argument("--browser-path", help="Optional Chromium executable")
    args = parser.parse_args()
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=False)
    result = {
        "fixture": FIXTURE.relative_to(ROOT).as_posix(),
        "inputs": {p.name: digest(p) for p in sorted(FIXTURE.iterdir())
                   if p.suffix in {".html", ".js", ".css"}},
        "scriptSha256": digest(Path(__file__)),
        "locale": "zh-CN", "deviceScaleFactor": 1, "markers": MARKERS,
        "scope": "Synthetic titles and bodies in the authored study. Enter on list, save and return "
                 "controls. Read the editor after reload. No service, user study or aesthetic score.",
        "runs": [],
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
                    for case in CASES:
                        result["runs"].append(observe(browser, origin, out, width, height, case))
                browser.close()
        finally:
            server.shutdown()
            thread.join()
    (out / "reentry.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                                      encoding="utf-8")


if __name__ == "__main__":
    main()
