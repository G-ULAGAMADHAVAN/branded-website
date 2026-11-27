#!/usr/bin/env python3
"""Check a built site against the branded-website motion rules.

Usage: python3 check_motion.py <site-folder> [--max-ms N]

Reads --dur-max from the site's CSS (or --max-ms) and reports:
  - UI transition/animation durations (plus delays) above the limit
  - whether prefers-reduced-motion is handled
  - whether the background pauses on visibilitychange
Infinite animations (ambient loops) are listed but not failed.
Exit code 1 if anything fails.
"""
import re
import sys
from pathlib import Path


def to_ms(value: str) -> float:
    value = value.strip()
    if value.endswith("ms"):
        return float(value[:-2])
    if value.endswith("s"):
        return float(value[:-1]) * 1000
    return float(value)


TIME = r"(\d*\.?\d+m?s)\b"


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    root = Path(sys.argv[1])
    max_ms = None
    if "--max-ms" in sys.argv:
        max_ms = float(sys.argv[sys.argv.index("--max-ms") + 1])

    css_files = [p for p in root.rglob("*.css") if "node_modules" not in p.parts]
    js_files = [p for p in root.rglob("*.js") if "node_modules" not in p.parts]
    html_files = list(root.rglob("*.html"))
    css_text = {p: p.read_text(errors="ignore") for p in css_files}
    # inline <style> blocks count as CSS too
    for p in html_files:
        for i, block in enumerate(re.findall(r"<style[^>]*>(.*?)</style>", p.read_text(errors="ignore"), re.S)):
            css_text[Path(f"{p}#style{i}")] = block

    # resolve simple duration tokens: --dur-x: 320ms;
    tokens = {}
    for text in css_text.values():
        for name, val in re.findall(r"(--[\w-]+)\s*:\s*" + TIME + r"\s*;", text):
            tokens.setdefault(name, to_ms(val))
    if max_ms is None:
        max_ms = tokens.get("--dur-max")
    if max_ms is None:
        print("FAIL  no --dur-max token found (add it to tokens.css) and no --max-ms given")
        return 1

    failures, ambient = [], []
    decl = re.compile(r"(transition|animation)(?:-duration|-delay)?\s*:\s*([^;}{]+)")
    for path, text in css_text.items():
        # skip rules inside the reduced-motion media query
        stripped = re.sub(r"@media[^{]*prefers-reduced-motion[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", "", text)
        for line_no, line in enumerate(stripped.splitlines(), 1):
            for prop, value in decl.findall(line):
                resolved = re.sub(r"var\((--[\w-]+)[^)]*\)",
                                  lambda m: f"{tokens[m.group(1)]}ms" if m.group(1) in tokens else "0ms", value)
                for part in resolved.split(","):
                    times = [to_ms(t) for t in re.findall(TIME, part)]
                    total = sum(times[:2])  # duration + delay
                    if prop == "animation" and "infinite" in part:
                        ambient.append(f"{path}:{line_no}  {part.strip()}")
                    elif total > max_ms:
                        failures.append(f"{path}:{line_no}  {prop}: {part.strip()}  = {total:.0f}ms")

    all_text = "\n".join(css_text.values()) + "\n".join(p.read_text(errors="ignore") for p in js_files)
    checks = [
        ("prefers-reduced-motion handled", "prefers-reduced-motion" in all_text),
        ("background pauses on visibilitychange", "visibilitychange" in all_text or "document.hidden" in all_text),
    ]

    print(f"Max UI duration: {max_ms:.0f}ms")
    for f in failures:
        print("FAIL  " + f)
    if not failures:
        print("PASS  all UI durations (incl. delays) within the limit")
    for name, ok in checks:
        print(("PASS  " if ok else "FAIL  ") + name)
    if ambient:
        print("INFO  ambient loops (allowed, check they are subtle):")
        for a in ambient:
            print("      " + a)
    print("NOTE  JS-driven durations (GSAP, WAAPI, setTimeout) are not checked; review motion.js by hand.")
    return 1 if failures or not all(ok for _, ok in checks) else 0


if __name__ == "__main__":
    sys.exit(main())
