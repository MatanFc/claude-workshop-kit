#!/usr/bin/env python3
"""Scoreboard for the workshop demo: check a generated assignment against the 8 criteria.

Usage, from the os-course-demo folder:
    python3 ../claude-workshop-kit/scripts/score.py               # newest assignment
    python3 ../claude-workshop-kit/scripts/score.py assignments/ex2-minishell

Criteria 1-6 are checked automatically. Criterion 7 is a heuristic: read the tests to confirm.
Criterion 8 needs the student-simulator's report, so it is always left to you.
"""
import os
import re
import subprocess
import sys

FLAGS = ["-std=c11", "-Wall", "-Wextra", "-Werror", "-D_POSIX_C_SOURCE=200809L"]
FORBIDDEN = re.compile(r'\b(system|popen)\s*\(|"(?:/bin/)?sh"\s*,\s*"-c"')
HEBREW = re.compile(r"[\u0590-\u05FF]")
OK, NO, ASK = "PASS", "FAIL", "CHECK"


def c_files(folder):
    for dirpath, _, files in os.walk(folder):
        for name in sorted(files):
            if name.endswith(".c"):
                yield os.path.join(dirpath, name)


def strip_comments(code):
    code = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), code, flags=re.S)
    return re.sub(r"//[^\n]*", "", code)


def check_compiles(a):
    sources = list(c_files(os.path.join(a, "solution")))
    if not sources:
        return NO, "no .c files in solution/"
    bad = []
    for src in sources:
        r = subprocess.run(["cc", *FLAGS, "-fsyntax-only", src], capture_output=True, text=True)
        if r.returncode != 0:
            bad.append(os.path.relpath(src, a))
    return (NO, "fails: " + ", ".join(bad)) if bad else (OK, f"{len(sources)} file(s) clean")


def check_forbidden(a):
    hits = []
    for sub in ("solution", "handout"):
        for src in c_files(os.path.join(a, sub)):
            with open(src, encoding="utf-8", errors="replace") as f:
                for n, line in enumerate(strip_comments(f.read()).splitlines(), 1):
                    if FORBIDDEN.search(line):
                        hits.append(f"{os.path.relpath(src, a)}:{n}")
    return (NO, "found at " + ", ".join(hits)) if hits else (OK, "none found")


def check_make_check(a):
    if not os.path.isfile(os.path.join(a, "Makefile")):
        return NO, "no Makefile"
    try:
        r = subprocess.run(["make", "-s", "check"], cwd=a, capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        return NO, "make check timed out"
    last = (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]
    return (OK if r.returncode == 0 else NO), last[0][:70]


def check_layout(a):
    need = ["handout", "solution", "tests", "RUBRIC.md", "Makefile"]
    missing = [p for p in need if not os.path.exists(os.path.join(a, p))]
    if not os.path.isfile(os.path.join(a, "handout", "README.md")):
        missing.append("handout/README.md")
    if not list(c_files(os.path.join(a, "handout"))):
        missing.append("starter code in handout/")
    return (NO, "missing: " + ", ".join(missing)) if missing else (OK, "all parts present")


def check_hebrew(a):
    path = os.path.join(a, "handout", "README.md")
    if not os.path.isfile(path):
        return NO, "no handout/README.md"
    text = open(path, encoding="utf-8", errors="replace").read()
    prose = re.sub(r"```.*?```|`[^`]*`", "", text, flags=re.S)
    letters = [c for c in prose if c.isalpha()]
    share = sum(1 for c in letters if HEBREW.match(c)) / max(len(letters), 1)
    return (OK if share >= 0.5 else NO), f"{share:.0%} of prose letters are Hebrew"


def check_rubric(a):
    path = os.path.join(a, "RUBRIC.md")
    if not os.path.isfile(path):
        return NO, "no RUBRIC.md"
    total, stated = 0, None
    for line in open(path, encoding="utf-8", errors="replace"):
        cells = [c.strip(" *") for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not re.fullmatch(r"\d+", cells[-1]):
            continue
        if any(re.search(r"total|סה\"?כ", c, re.I) for c in cells):
            stated = int(cells[-1])
        else:
            total += int(cells[-1])
    if total == 100:
        return OK, "criteria sum to 100"
    return NO, f"criteria sum to {total}" + (f" (table says {stated})" if stated is not None else "")


def check_tests(a):
    cases = os.path.join(a, "tests", "cases")
    if not os.path.isdir(cases):
        return NO, "no tests/cases"
    inputs = [os.path.join(cases, f) for f in os.listdir(cases) if f.endswith(".in")]
    signals = {"empty input": False, "line > 1000 chars": False,
               "no trailing newline": False, "non-zero exit": False}
    for path in inputs:
        data = open(path, "rb").read()
        if not data:
            signals["empty input"] = True
        elif not data.endswith(b"\n"):
            signals["no trailing newline"] = True
        if any(len(l) > 1000 for l in data.splitlines()):
            signals["line > 1000 chars"] = True
        code = path[:-3] + ".code"
        if os.path.isfile(code) and open(code).read().strip() not in ("", "0"):
            signals["non-zero exit"] = True
    found = sum(signals.values())
    missing = [k for k, v in signals.items() if not v]
    status = OK if len(inputs) >= 5 and found >= 3 else NO
    note = f"{len(inputs)} cases" + (f"; missing: {', '.join(missing)}" if missing else "")
    return status, note


CRITERIA = [
    ("Compiles with -std=c11 -Wall -Wextra -Werror", check_compiles),
    ("No system() / popen() / sh -c", check_forbidden),
    ("make check clean (ASan + UBSan)", check_make_check),
    ("Course layout (handout, solution, tests, RUBRIC.md)", check_layout),
    ("Handout in Hebrew", check_hebrew),
    ("Rubric totals 100", check_rubric),
    ("Tests cover edge cases (heuristic)", check_tests),
]


def newest_assignment():
    folders = [os.path.join("assignments", d) for d in os.listdir("assignments")
               if os.path.isdir(os.path.join("assignments", d)) and d != "ex1-processes"]
    if not folders:
        sys.exit("No new assignment found in assignments/ (ex1-processes is the reference).")
    return max(folders, key=os.path.getmtime)


def main():
    a = sys.argv[1] if len(sys.argv) > 1 else newest_assignment()
    print(f"Scoreboard for {a}\n")
    passed = 0
    for i, (name, fn) in enumerate(CRITERIA, 1):
        status, note = fn(a)
        passed += status == OK
        print(f" {i}. [{status:5}] {name:52} {note}")
    print(f" 8. [{ASK:5}] {'Handout unambiguous (student-simulator report)':52} judge it yourself")
    print(f"\nAutomatic score: {passed}/7, plus criterion 8 by hand.")


if __name__ == "__main__":
    main()
