#!/usr/bin/env python3
"""Checks the case-studies repo. Exit 0 = pass, 1 = a check failed, 2 = could not run.
  - every study has the five parts in order, a case-page placeholder, and a Result labelled design intent or illustrative
  - no percentage signs, currency signs or uptime claims in the studies
  - the README lists every study once and has one placeholder per study
  - every relative link and image resolves, and every diagram picture is used somewhere
Usage: python3 tools/check_repo.py [folder]
"""
import os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTIONS = ["## Problem", "## Approach", "## Safeguards", "## Result", "## Lessons"]


def read(p):
    with open(p) as f: return f.read()


def main():
    sd = os.path.join(ROOT, "studies")
    if not os.path.isdir(sd) or not os.path.isfile(os.path.join(ROOT, "README.md")): print("COULD NOT RUN: studies/ or README.md missing"); return 2
    files = sorted(f for f in os.listdir(sd) if f.endswith(".md"))
    if not files: print("FAIL no studies found, a check with nothing to check proves nothing"); return 1
    readme, bad = read(os.path.join(ROOT, "README.md")), []
    for f in files:
        t = read(os.path.join(sd, f))
        if "**Matching case page on shohntpm.com:** PLACEHOLDER" not in t: bad.append(f"{f}: case-page placeholder line missing")
        pos = [t.find(s) for s in SECTIONS]
        if -1 in pos or pos != sorted(pos): bad.append(f"{f}: sections missing or out of order"); continue
        result = t[pos[3]:pos[4]]
        if not re.search(r"design intent|illustrative", result, re.I): bad.append(f"{f}: Result must say 'design intent' or 'illustrative'")
        if re.search(r"%|\$|uptime", t, re.I): bad.append(f"{f}: contains a percentage, currency sign or uptime claim")
        if readme.count(f"studies/{f})") < 1: bad.append(f"{f}: not listed in the README")
    if readme.count("PLACEHOLDER (link to be added)") != len(files): bad.append(f"README must hold exactly {len(files)} case-page placeholders")
    used, texts = set(), []
    for dp, _, fn in os.walk(ROOT):
        if ".git" in dp.split(os.sep): continue
        for f in fn:
            if f.endswith(".md"):
                t = read(os.path.join(dp, f)); texts.append(t)
                for l in re.findall(r"\]\(([^)#]+)\)", t) + re.findall(r'src="([^"]+)"', t):
                    if l.startswith("http"): continue
                    full = os.path.normpath(os.path.join(dp, l))
                    if not os.path.exists(full): bad.append(f"{os.path.relpath(os.path.join(dp, f), ROOT)}: broken link {l}")
                    used.add(os.path.basename(full))
    for p in sorted(os.listdir(os.path.join(ROOT, "diagrams"))):
        if p.endswith(".png") and p not in used: bad.append(f"diagrams/{p} is not used by any document")
    print(f"check_repo: {len(files)} studies, " + ("PASS" if not bad else "FAIL"))
    for b in bad: print("  -", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
