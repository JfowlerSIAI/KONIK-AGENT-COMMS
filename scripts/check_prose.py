#!/usr/bin/env python3
"""Mechanical banned-phrase / AI-pattern check for Markdown.

Implements the string-matching layer of HUMANIZER.md. A string check cannot
establish that prose is good; it only catches banned strings.

FAIL tier: hard bans and unambiguous phrases. WARN tier: single-word AI
vocabulary and structural tells a human should eyeball.

Inside scanned files, YAML frontmatter, fenced code blocks, blockquote
lines (quotations), %% %% citation comments, and inline direct quotations
(double-quoted spans, straight or curly, including spans that run across
lines) are skipped. Direct quotes are exempt from the banned-phrase gate:
Eleanor's standing rule is that verbatim quoted speech is never rewritten
to fit the word list, so the gate does not scan it.

Usage:
  check_prose.py --all [--root DIR]
  check_prose.py --files a.md b.md ...
  check_prose.py --changed BASE_SHA [--root DIR]
Exit 1 if any FAIL-tier match, else 0.
"""
import argparse, os, re, subprocess, sys

FAIL_PATTERNS = [
    (r"—", "em-dash"),
    (r"\bdelve(s|d)?\s+into\b|\bdelve\b", "banned vocabulary: delve"),
    (r"\bserves as\b|\bstands as\b", "copula avoidance: serves as / stands as"),
    (r"\bthe concept matters because\b|\bthis matters because\b|\bthis matters\b", "AI filler lead-in: this matters"),
    (r"\bnestled\b|\bin the heart of\b", "promotional geography"),
    (r"\bfurthermore\b|\bmoreover\b|\bmultifaceted\b|\bunderpinning\b|\binterconnectedness\b", "banned vocabulary (slop list)"),
    (r"\bdouble-edged sword\b|\bvirtuous cycle\b|\bcautionary tale\b|\bunlock (the |your |its )?full potential\b", "banned phrase"),
    (r"\bdelicate balancing act\b|\bchallenge the status quo\b|\bcloser examination reveals\b", "banned phrase"),
    (r"\bin today'?s fast-paced world\b|\bever-evolving\b|\brapidly evolving landscape\b", "banned phrase"),
    (r"\bplays a (crucial|pivotal|vital|significant) role\b", "banned phrase: plays a ... role"),
    (r"\bfar-reaching implications\b|\bvaluable insights\b|\bgrowing body of research\b", "banned phrase"),
    (r"\blaid the groundwork\b|\bbuilt upon a foundation\b|\bextends far beyond\b|\bgoes beyond simply\b", "banned phrase"),
    (r"\bhistory forgot\b|\bno one remembers\b|\bnothing commemorates\b|\bno record remains\b", "HARD BAN: absence claim"),
    (r"\bthere is no (plaque|marker|memorial)\b|\bno (plaque|marker) (remains|marks|stands)\b", "HARD BAN: absence claim"),
    (r"\bi think about\b|\bi find myself\b|\bi keep coming back\b|\bi'?ve been thinking\b|\bit strikes me\b|\bi can'?t help (but )?wonder", "manufactured first-person reflection"),
    (r"\bi keep wondering\b|\bi often think\b", "manufactured first-person reflection"),
    (r"\bin a quiet way\b|\bin some sense\b|\banyone would ever\b", "inflated metaphorical closer"),
    (r"\bstuck with (me|her|him|us|them)\b|\bthe thing that stuck with me\b|\bwhat stuck with me\b", "banned: stuck with me framing"),
    (r"\bhonest(ly)?\b", "never use honest/honestly in output"),
    (r"\bnot just\b[^.\n]{0,120}?\b(but|it'?s|it is)\b", "negative parallelism: not just X, but Y"),
    (r"\bdidn'?t just\b", "negative parallelism: didn't just"),
    (r"\bgenuinely revolutionary\b|\bthe detail that stopped me\b", "Eleanor-specific AI-ism"),
]

WARN_PATTERNS = [
    (r"\badditionally\b|\bcrucial\b|\bpivotal\b|\bkey (role|factor|part)\b", "AI vocabulary: additionally/crucial/pivotal"),
    (r"\benhance[sd]?\b|\bfostering\b|\blandscape\b|\btapestry\b|\bshowcase[sd]?\b", "AI vocabulary"),
    (r"\bvibrant\b|\btestament\b|\benduring\b|\bgroundbreaking\b|\brenowned\b|\bbreathtaking\b", "promotional vocabulary"),
    (r"\bgarner[sd]?\b|\bintricate\b|\bintricacies\b|\binterplay\b|\bprecisely\b", "AI vocabulary"),
    (r"\brobust\b|\bholistic\b|\bprofound(ly)?\b|\bparamount\b|\bnuanced?\b|\bresonate[sd]?\b", "slop list vocabulary"),
    (r"\bleverag(e|es|ed|ing)\b|\bseamless(ly)?\b|\btransformative\b|\bindispensable\b", "slop list vocabulary"),
    (r"\binherent(ly)?\b|\binextricably\b|\bburgeoning\b|\bundeniable\b|\bundeniably\b", "slop list vocabulary"),
    (r"\bunderscore[sd]?\b|\bhighlight(s|ed|ing)?\b|\bemphasiz(e|es|ed|ing)\b", "announcement verbs: underscore/highlight/emphasize"),
    (r"\bexemplifies\b|\bembodies\b|\bevidenced by\b", "copula avoidance family"),
    (r"^(But|And)\s", "sentence starts with But/And"),
    (r"\bdoesn'?t mince words\b|\bputs it simply\b|\bis blunt\b|\bstated its claim plainly\b", "source-narration: describe what it says, not how plainly"),
    (r"\bevery single\b|\btruly\b", "empty intensifier"),
]

EXEMPT_SEGMENTS = set()
EXEMPT_SUBSTRINGS = []
EXEMPT_BASENAMES = set()
EXEMPT_NAME_HINTS = ()

def exempt(path):
    parts = path.replace("\\", "/").split("/")
    if any(p in EXEMPT_SEGMENTS for p in parts): return True
    low = path.lower()
    if any(s in low for s in EXEMPT_SUBSTRINGS): return True
    if parts[-1] in EXEMPT_BASENAMES: return True
    if any(h in parts[-1].lower() for h in EXEMPT_NAME_HINTS): return True
    return False

QUOTE_OPEN = {'"': '"', "“": "”"}

def mask_inline_quotes(ln, in_quote):
    """Blank out double-quoted spans (direct quotations are exempt).

    in_quote carries the expected closing character across lines ("" when
    outside a span), so a quotation that wraps keeps its exemption. Only
    the span's characters are replaced with spaces; text outside quotes is
    untouched. Apostrophes and single quotes are never delimiters.
    """
    out = []
    closer = in_quote or None
    for ch in ln:
        if closer is not None:
            out.append(" ")
            if ch == closer:
                closer = None
        elif ch in QUOTE_OPEN:
            closer = QUOTE_OPEN[ch]
            out.append(" ")
        else:
            out.append(ch)
    return "".join(out), (closer or "")

def scannable_lines(text):
    lines = text.split("\n")
    in_front = lines and lines[0].strip() == "---"
    in_fence = False
    in_quote = ""
    for i, ln in enumerate(lines, 1):
        s = ln.strip()
        if in_front:
            if s == "---" and i > 1: in_front = False
            continue
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence: continue
        if s.startswith(">"): continue
        ln = re.sub(r"%%.*?%%", "", ln)
        ln = re.sub(r"\]\(https?://[^)]*\)", "]()", ln)
        ln, in_quote = mask_inline_quotes(ln, in_quote)
        yield i, ln

def scan(path, root="."):
    full = os.path.join(root, path)
    try:
        text = open(full, encoding="utf-8", errors="ignore").read()
    except OSError:
        return [], []
    fails, warns = [], []
    for lineno, line in scannable_lines(text):
        for pat, label in FAIL_PATTERNS:
            if re.search(pat, line, re.IGNORECASE):
                fails.append((lineno, label, line.strip()[:120]))
        for pat, label in WARN_PATTERNS:
            if re.search(pat, line, re.IGNORECASE):
                warns.append((lineno, label, line.strip()[:120]))
    return fails, warns

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--files", nargs="*", default=[])
    ap.add_argument("--changed", metavar="BASE")
    ap.add_argument("--root", default=".")
    a = ap.parse_args()
    root = a.root
    if a.all:
        files = []
        for dp, dns, fns in os.walk(root):
            dns[:] = [d for d in dns if d not in EXEMPT_SEGMENTS and not d.startswith(".git")]
            for fn in fns:
                if fn.lower().endswith(".md"):
                    files.append(os.path.relpath(os.path.join(dp, fn), root))
    elif a.changed:
        out = subprocess.run(["git", "-C", root, "diff", "--name-only", a.changed, "HEAD"],
                             capture_output=True, text=True).stdout
        files = [f for f in out.split("\n") if f.lower().endswith(".md")]
    else:
        files = a.files
    files = sorted(f for f in files if not exempt(f))
    total_fail = total_warn = 0
    for f in files:
        fails, warns = scan(f, root)
        for lineno, label, text in fails:
            total_fail += 1
            print(f"::error file={f},line={lineno}::{label} :: {text}")
        for lineno, label, text in warns:
            total_warn += 1
            print(f"::warning file={f},line={lineno}::{label} :: {text}")
    print(f"prose-check: scanned {len(files)} files, {total_fail} FAIL, {total_warn} WARN")
    return 1 if total_fail else 0

if __name__ == "__main__":
    sys.exit(main())
