#!/usr/bin/env python3
"""course_build.py, start a new FUTIA course document and verify it.

Three commands:

  new    scaffold a course folder from templates/master.tex
  check  compile a document and gate it against the skill's delivery rules
  selftest  prove the gate still bites (regression suite for the gate itself)

  course_build.py new --course GET208 --title "Strength of Materials" \
      --theme Titanium --accent B87333 --out /var/minis/workspace/futia/GET208
  course_build.py check /var/minis/workspace/futia/GET208/notes.tex
  course_build.py selftest

Layout rule: every document lives in its own folder with a figures/ folder
beside the .tex file, so image paths are always figures/x.png and never
depend on where the compile was launched from.

check FAILS on any of these:
  - tectonic exits non-zero, no PDF appears, or no build log is written
  - a TeX error line, or an undefined reference or citation
  - a dash as a character, as \\textemdash, as "--", or as a spaced hyphen
  - a placeholder marker, or template metadata or the template chapter
  - an example without Solution, Check and Final answer in that order
  - a filled or undeclared color box, a box background that is not white,
    an accent color on body text, or a second accent definition
  - an includegraphics target that does not exist, or a raster figure that
    never reaches the PDF
  - "??" in the text, or a PDF with no extractable text
  - a sentence starting with a first-person verb
  - a required tool missing, since a silent skip would make this a rubber
    stamp

check WARNS, without failing, on:
  - an overfull or underfull box
  - a vector figure, which is not a bitmap and cannot be counted
  - a page with no text and no bitmap

What check cannot decide: whether a Solution is substantive rather than a
restatement, whether a second verification is genuinely independent, and
whether a diagram is legible. Those need a human content review.

Rendered pages land in _pages/ beside the PDF so they can be opened and
looked at. The PDF is published only if every check passes, so a bad
compile cannot replace a good one.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.path.join(SKILL_DIR, "templates", "master.tex")
DIAGRAMS = os.path.join(SKILL_DIR, "scripts", "handdrawn_diagram.py")

REQUIRED_TOOLS = ("tectonic", "pdftotext", "pdftoppm", "pdfimages")

PLACEHOLDERS = (
    "[insert", "[fill", "TBD", "TODO", "FIXME", "XXX",
    "lorem ipsum", "insert here", "to be completed", "fill in later",
    "write derivation", "replace with", "your answer here",
)

# Exact field values and chapter title that identify the untouched scaffold.
# Avoid generic phrases here: a substring rule can reject real course prose.
TEMPLATE_FIELDS = {
    "coursecode": "COURSE 000",
    "coursetitle": "Course Title Here",
    "coursetheme": "Theme Name",
}

TEX_SPECIALS = {
    "\\": r"\textbackslash{} ",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}


def tex_escape(text):
    """Make user supplied text safe inside a LaTeX argument."""
    return "".join(TEX_SPECIALS.get(ch, ch) for ch in text)


def required_tools_missing():
    return [t for t in REQUIRED_TOOLS if not shutil.which(t)]


def strip_tex_comments(source):
    """Drop unescaped TeX comments without treating \\% as a comment."""
    kept = []
    for line in source.splitlines():
        out, slashes = [], 0
        for ch in line:
            if ch == "%" and slashes % 2 == 0:
                break
            out.append(ch)
            slashes = slashes + 1 if ch == "\\" else 0
        kept.append("".join(out))
    return "\n".join(kept)


def text_mode_source(source):
    """Mask math spans so subtraction is not mistaken for prose dashes."""
    source = strip_tex_comments(source)
    patterns = (
        r"\\begin\{verbatim\}[\s\S]*?\\end\{verbatim\}",
        r"\\url\{[^}]*\}",
        r"\\href\{[^}]*\}\{[^}]*\}",
        r"\\verb\*?([^a-zA-Z\s]).*?\1",
        r"\\\[[\s\S]*?\\\]",
        r"\\\([\s\S]*?\\\)",
        r"\\begin\{(?:equation\*?|align\*?|gather\*?|multline\*?|displaymath|math|split|aligned|cases|array)\}"
        r"[\s\S]*?\\end\{(?:equation\*?|align\*?|gather\*?|multline\*?|displaymath|math|split|aligned|cases|array)\}",
        r"\$\$[\s\S]*?\$\$",
        r"\$(?!\$)[^$]*?\$",
    )
    for pattern in patterns:
        source = re.sub(pattern, " ", source)
    return source


def dash_issues(source):
    """List dash-like punctuation in TeX text mode, not mathematical minus."""
    text = text_mode_source(source)
    issues = []
    if re.search(r"[\u2010-\u2015\u2212]", text):
        issues.append("Unicode dash/minus character")
    if re.search(r"\\text(?:em|en)dash(?![a-zA-Z])", text):
        issues.append(r"\textemdash or \textendash command")
    if re.search(r"(?<!\\)-{2,}", text):
        issues.append("TeX double/triple hyphen dash")
    if re.search(r"(?<!\\)\s-\s", text):
        issues.append("spaced hyphen separator")
    return issues


FIRST_PERSON = (
    r"I\s+(?:am|was|were|have|had|do|did|get|got|find|found|compute|"
    r"computed|calculate|calculated|will|would|can|cannot|need|want|see|"
    r"show|take|use|used|apply|applied|consider|solve|solved|assume|check|"
    r"present|derive|state|start|begin)\b"
)
FIRST_PERSON_SHORT = r"I['\u2019](?:m|ve|ll)\b"


def sentence_initial_i(text):
    """Find first-person starts after folding line wraps inside paragraphs.

    Only known first-person verbs count, so a physics sentence whose
    symbol is I ("I flows through the coil") and a caption such as
    "Fig. I beam" are not false hits.
    """
    hits = []
    for para in re.split(r"\n\s*\n", text):
        flat = re.sub(r"\s+", " ", para).strip()
        if re.search(r"(?:^|[.!?]\s+)(?:" + FIRST_PERSON + "|"
                     + FIRST_PERSON_SHORT + ")", flat):
            hits.append(flat[:100])
    return hits

# ----------------------------------------------------------------- new

def new(args):
    out = os.path.abspath(args.out)
    if os.path.commonpath([out, SKILL_DIR]) == SKILL_DIR:
        print("refusing to scaffold inside the skill folder:", out)
        return 2
    if not re.fullmatch(r"[0-9A-Fa-f]{6}", args.accent):
        print("--accent must be six hex digits, got", args.accent)
        return 2

    if not args.name.endswith(".tex") or os.path.basename(args.name) != args.name:
        print("--name must be a .tex filename, not a path")
        return 2
    src = os.path.join(out, args.name)
    os.makedirs(os.path.join(out, "figures"), exist_ok=True)
    if os.path.exists(src):
        print("refusing to overwrite existing file:", src)
        return 2
    tex = open(MASTER, encoding="utf-8").read()

    for macro, value in (("coursecode", args.course),
                         ("coursetitle", args.title),
                         ("coursetheme", args.theme)):
        tex = re.sub(r"\\newcommand\{\\%s\}\{[^}]*\}" % macro,
                     "\\\\newcommand{\\\\%s}{%s}" % (macro, tex_escape(value)),
                     tex)
    tex = re.sub(r"\\definecolor\{accent\}\{HTML\}\{[0-9A-Fa-f]{6}\}",
                 "\\\\definecolor{accent}{HTML}{%s}" % args.accent.upper(), tex)
    # the template points at the packaged demo figure, make it local
    tex = tex.replace("../sample/figures/demo_fbd.png", "figures/demo_fbd.png")

    shutil.copy(os.path.join(SKILL_DIR, "sample", "figures", "demo_fbd.png"),
                os.path.join(out, "figures", "demo_fbd.png"))
    with open(src, "w", encoding="utf-8") as fh:
        fh.write(tex)

    print("created", src)
    print("accent #%s, figures in %s/figures" % (args.accent.upper(), out))
    print("the scaffold still holds the template's demo chapter, so check")
    print("will FAIL until that chapter is replaced with real content.")
    print("next: course_build.py check %s" % src)
    return 0


# --------------------------------------------------------------- check

def pdf_images(pdf):
    """Return (distinct embedded image objects, set of pages carrying one)."""
    out = subprocess.run(["pdfimages", "-list", pdf],
                         capture_output=True, text=True).stdout
    objects, pages = set(), set()
    oi, ii = None, None
    for line in out.splitlines():
        cols = line.split()
        if cols and cols[0] == "page" and "object" in cols:
            oi = cols.index("object")
            ii = cols.index("ID") if "ID" in cols else oi + 1
            continue
        if oi is None or len(cols) <= max(oi, ii) or not cols[0].isdigit():
            continue
        if cols[2] == "image":
            objects.add((cols[oi], cols[ii]))
            pages.add(int(cols[0]))
    return len(objects), pages


RASTER = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tif", ".tiff")


def image_gap(expected, actual):
    """Guard for figures that are referenced but never reach the page."""
    if actual >= expected:
        return None
    return "figures missing from the PDF: %d asked for, %d embedded" % (
        expected, actual)


def check(path):
    path = os.path.abspath(path)
    root = os.path.dirname(path)
    fails, warns = [], []

    missing_tools = required_tools_missing()
    if missing_tools:
        print("MISSING TOOL:", ", ".join(missing_tools))
        print("the gate needs all of", ", ".join(REQUIRED_TOOLS))
        print("see references/compile_here.md")
        return 2

    stem = os.path.splitext(path)[0]
    pdf, logf = stem + ".pdf", stem + ".log"
    build_dir = tempfile.mkdtemp(prefix=".futia-build-", dir=root)
    stage_pdf = os.path.join(build_dir, os.path.basename(pdf))
    stage_log = os.path.join(build_dir, os.path.basename(logf))

    proc = subprocess.run(["tectonic", "-X", "compile", "--keep-logs",
                           "--outdir", build_dir, path],
                          cwd=root, capture_output=True, text=True)
    stream = proc.stdout + proc.stderr
    if not os.path.exists(stage_log):
        fails.append("tectonic log missing, cannot verify TeX warnings")
        log = ""
    else:
        log = open(stage_log, encoding="utf-8", errors="replace").read()

    if proc.returncode != 0 or not os.path.exists(stage_pdf):
        fails.append("compile failed (exit %d)" % proc.returncode)
        print(stream[-3000:])
    tex_errors = [l for l in log.splitlines() if l.startswith("!")]
    tex_errors += [l for l in stream.splitlines() if l.startswith("error:")]
    if tex_errors:
        fails.append("%d TeX error lines, first: %s"
                     % (len(tex_errors), tex_errors[0].strip()[:120]))
    # Undefined cross-references and citations have distinct LaTeX wording.
    # Do not fail on every warning containing the word "undefined", since
    # font-shape substitution warnings are often harmless.
    undefined = [l for l in log.splitlines()
                 if "undefined" in l.lower()
                 and ("reference" in l.lower() or "citation" in l.lower())]
    if undefined:
        fails.append("%d undefined references or citations, first: %s"
                     % (len(undefined), undefined[0].strip()[:120]))
    print("compile: %s" % ("clean" if not fails else "see failures"))

    source = open(path, encoding="utf-8").read()
    clean_source = strip_tex_comments(source)
    dash_hits = dash_issues(source)
    if dash_hits:
        fails.append("dash separators in source: %s" % "; ".join(dash_hits))

    # Check metadata fields exactly, and only count the scaffold heading
    # when the original instructional paragraph is still present too.
    for macro, value in TEMPLATE_FIELDS.items():
        if re.search(r"\\newcommand\s*\{\\%s\}\s*\{%s\}" %
                     (macro, re.escape(value)), clean_source):
            fails.append("template metadata field still present: %s" % macro)
    if re.search(r"\\chapter\s*\{\s*Worked Example Pattern\s*\}", clean_source):
        fails.append("template chapter title still present")
    for marker in PLACEHOLDERS:
        if marker.lower() in clean_source.lower():
            fails.append("placeholder %r in source" % marker)

    body = clean_source.split(r"\begin{document}", 1)[-1]
    examples = list(re.finditer(r"\\begin\{example\}.*?\\end\{example\}",
                                body, re.S))
    for idx, example in enumerate(examples, 1):
        end = examples[idx].start() if idx < len(examples) else len(body)
        section = body[example.end():end]
        solution = section.find(r"\Solution")
        verify = section.find(r"\Verify")
        final = section.find(r"\begin{finalanswer}")
        if solution < 0 or verify < 0 or final < 0 or not solution < verify < final:
            fails.append("Example %d must contain Solution, Check, Final answer in order" % idx)

    # The shipped template permits only its two unfilled callout boxes.
    box_names = re.findall(r"\\newtcolorbox\s*\{([^}]+)\}", clean_source)
    if sorted(box_names) != ["assumptionbox", "finalanswer"]:
        fails.append("only assumptionbox and finalanswer may be declared as tcolorboxes")
    if re.search(r"\\begin\s*\{tcolorbox\*?\}|\\(?:tcbox|colorbox|fcolorbox"
                 r"|DeclareTColorBox|newtcolorbox)\b", body):
        fails.append("filled or ad hoc color box command in document body")
    for env in ("assumptionbox", "finalanswer"):
        match = re.search(r"\\newtcolorbox\s*\{" + env + r"\}\s*\{([^}]*)\}",
                          clean_source, re.S)
        if not match:
            fails.append("%s declaration missing" % env)
            continue
        spec = re.sub(r"\\s+", "", match.group(1))
        colbacks = re.findall(r"colback=([^,}]+)", spec)
        if not colbacks or colbacks[-1].lower() != "white":
            fails.append("%s background is not white (last colback)" % env)
        frame = re.findall(r"colframe=([^,}]+)", spec)
        want = "black!70" if env == "assumptionbox" else "black"
        if not frame or frame[-1] != want:
            fails.append("%s border is not %s" % (env, want))
        if env == "assumptionbox" and not re.search(r"boxrule=0\.\d+pt", spec):
            fails.append("assumptionbox rule is not thin")
        if env == "finalanswer" and not (re.search(r"toprule=0\.\d+pt", spec)
                                         and re.search(r"bottomrule=0\.\d+pt", spec)):
            fails.append("finalanswer needs thin top and bottom rules only")

    # Extra body color commands can put the accent onto prose. The two
    # known accent commands on the title-page rules are allowed.
    base = open(MASTER, encoding="utf-8").read()
    base_body = base.split(r"\begin{document}", 1)[-1]
    color_cmd = re.compile(r"\\(?:textcolor|color)\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}")
    banned = re.compile(r"\\(?:rowcolor|cellcolor|pagecolor|colorlet|pgfsetfillcolor|definecolor)\b")
    content = body.split(r"\end{titlepage}", 1)[-1]
    extras = [c.strip() for c in color_cmd.findall(content) if c.strip() == "accent"]
    if extras:
        fails.append("accent color applied to body text: " + extras[0])
    if banned.search(content):
        fails.append("fill or color definition command in document body")

    # Course accent must stay a single six-digit color definition.
    accent_defs = re.findall(r"\\definecolor\s*\{accent\}\s*\{HTML\}\s*\{([0-9A-Fa-f]{6})\}", clean_source)
    if len(accent_defs) != 1:
        fails.append("expected exactly one six-digit accent color definition")

    refs = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", source)
    # Respect simple graphicspath entries as well as paths written inline.
    graphic_dirs = re.findall(r"\\graphicspath\s*\{((?:\s*\{[^}]*\}\s*)+)\}", source)
    search_dirs = [root]
    for group in graphic_dirs:
        search_dirs.extend(os.path.join(root, d) for d in re.findall(r"\{([^}]*)\}", group))
    absent, present = [], set()
    for ref in refs:
        candidates = [ref] if os.path.isabs(ref) else [os.path.join(d, ref) for d in search_dirs]
        target = next((candidate for candidate in candidates if os.path.exists(candidate)), None)
        if target is None:
            absent.append(ref)
        else:
            present.add(os.path.abspath(target))
    if absent:
        fails.append("image files missing: %s" % ", ".join(absent))

    if os.path.exists(stage_pdf):
        extracted = subprocess.run(["pdftotext", "-layout", stage_pdf, "-"],
                                   capture_output=True, text=True)
        if extracted.returncode != 0:
            fails.append("pdftotext failed, rendered text was not verified")
        txt = extracted.stdout
        if not txt.strip():
            fails.append("PDF has no extractable text")
        if txt.count("\u2014") or txt.count("\u2013"):
            fails.append("dashes in rendered text: %d em, %d en"
                         % (txt.count("\u2014"), txt.count("\u2013")))
        if re.search(r"(?:^|\s)\?\?(?:\s|$)", txt):
            fails.append("unresolved reference marker ?? in rendered text")
        initial_i = sentence_initial_i(txt)
        if initial_i:
            fails.append("sentence starts with I: %s" % initial_i[0])

        embedded, image_pages = pdf_images(stage_pdf)
        raster = [f for f in present if f.lower().endswith(RASTER)]
        vectors = [f for f in present if not f.lower().endswith(RASTER)]
        if vectors:
            warns.append("%d vector figure(s), not counted as bitmaps: %s"
                         % (len(vectors), ", ".join(os.path.basename(v) for v in vectors)))
        gap = image_gap(len(raster), embedded)
        if gap:
            fails.append(gap)

        pages = txt.split("\f")
        if pages and not pages[-1].strip() and len(pages) > 1:
            pages = pages[:-1]
        blank = [i + 1 for i, p in enumerate(pages)
                 if not p.strip() and (i + 1) not in image_pages]
        if blank:
            warns.append("pages with no text and no bitmap image: %s"
                         % ", ".join(str(b) for b in blank))

        shots = os.path.join(root, "_pages")
        shutil.rmtree(shots, ignore_errors=True)
        os.makedirs(shots, exist_ok=True)
        render = subprocess.run(["pdftoppm", "-r", "80", "-png", stage_pdf,
                                 os.path.join(shots, "p")],
                                capture_output=True, text=True)
        rendered = [f for f in os.listdir(shots) if f.endswith(".png")]
        if render.returncode != 0 or not rendered:
            fails.append("PDF page rendering failed: " + render.stderr[-300:])
        print("rendered %d pages to %s" % (len(rendered), shots))

    for line in log.splitlines():
        if "Overfull \\hbox" in line or "Underfull \\hbox" in line:
            warns.append("bad box: %s" % line.strip()[:120])
            break

    for w in warns:
        print("WARN:", w)
    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        shutil.rmtree(build_dir, ignore_errors=True)
        return 1

    # Publish atomically only after every automated check passes. This
    # preserves any previous good PDF if the new compile is bad.
    os.replace(stage_pdf, pdf)
    shutil.copy2(stage_log, logf)
    shutil.rmtree(build_dir, ignore_errors=True)
    print("PASS, compile clean, no dashes, no placeholders, no boilerplate,")
    print("      references resolved, %d figure(s) embedded" % len(refs))
    return 0


# ------------------------------------------------------------ selftest

CLEAN_BODY = r"""
\chapter{Stress and Strain}

\begin{definition}
Normal stress is the internal force per unit cross sectional area, and
strain is the resulting elongation per unit length.
\end{definition}

\begin{example}
A bar of length $L$ and area $A$ carries an axial load $P$. Find the
elongation $\delta$ and the strain energy stored in the bar.
\end{example}

\Solution
Axial equilibrium gives a constant internal force $P$ along the bar, so
the governing relation is $\delta = PL/(AE)$ with $E$ the Young modulus.

\begin{center}
\includegraphics[width=0.45\textwidth]{figures/bar.png}
\end{center}

\begin{assumptionbox}
\AssumptionLabel The bar is treated as uniform and linearly elastic, since
the source material gives no yield limit.
\end{assumptionbox}

\Verify
A second route: the strain energy is $U = P\delta/2$ for a linear load
path, and substituting $\delta$ returns $P^2L/(2AE)$, which matches the
direct integration of $P^2/(2AE)$ along the bar.
\begin{finalanswer}
\FinalAnswerLabel $\delta = PL/(AE)$, \quad $U = P^2L/(2AE)$
\end{finalanswer}
"""


def _write(path, text):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def _run_check(tex):
    proc = subprocess.run([sys.executable, os.path.abspath(__file__),
                           "check", tex], capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def selftest():
    start = time.time()
    if required_tools_missing():
        print("SELFTEST SKIPPED, missing", ", ".join(required_tools_missing()))
        return 2
    results = []

    def expect(name, cond):
        results.append((name, bool(cond)))
        print("%-46s %s" % (name, "ok" if cond else "FAILED"))

    work = tempfile.mkdtemp(prefix="futia_selftest_")
    tex = os.path.join(work, "notes.tex")

    # 1. tex escaping of user supplied title fields
    rc = subprocess.run([sys.executable, os.path.abspath(__file__), "new",
                         "--course", "GET208", "--title", "Bars & Beams 50%",
                         "--theme", "Titanium", "--accent", "B87333",
                         "--out", work], capture_output=True, text=True)
    scaffold = open(tex, encoding="utf-8").read()
    expect("new escapes LaTeX specials in title",
           rc.returncode == 0 and r"Bars \& Beams 50\%" in scaffold)
    expect("new rewrites the figure path",
           "figures/demo_fbd.png" in scaffold
           and "../sample/figures" not in scaffold)
    expect("new sets the accent colour", "{HTML}{B87333}" in scaffold)

    rc, out = subprocess.run([sys.executable, os.path.abspath(__file__),
                              "new", "--course", "X", "--title", "Y",
                              "--accent", "ZZZ", "--out",
                              os.path.join(work, "bad")],
                             capture_output=True, text=True).returncode, ""
    expect("new rejects a non hex accent", rc == 2)

    # 2. the scaffold must fail the gate, it is a template not a document
    rc, out = _run_check(tex)
    expect("scaffold fails the gate on template leftovers",
           rc == 1 and ("template" in out))

    # 3. a real document passes
    clean = scaffold
    head = clean.split("\\chapter{")[0]
    clean = head + CLEAN_BODY + "\n\\end{document}\n"
    _write(tex, clean)
    subprocess.run([sys.executable, DIAGRAMS], cwd=os.path.join(
        SKILL_DIR, "scripts"), capture_output=True, text=True)
    shutil.copy(os.path.join(SKILL_DIR, "sample", "figures", "demo_fbd.png"),
                os.path.join(work, "figures", "bar.png"))
    rc, out = _run_check(tex)
    expect("a real document passes the gate", rc == 0 and "PASS" in out)

    # 4. each rule has a known bad case, spliced into the prose
    cases = [
        ("em dash in prose", "\u2014", "dash separators"),
        ("en dash in prose", "\u2013", "dash separators"),
        ("placeholder marker", "[insert value]", "placeholder"),
        ("undefined reference", r"\ref{nope}", "undefined"),
        ("spaced hyphen separator", "load - including", "spaced hyphen"),
        ("TeX textemdash command", r"\textemdash{}", "textemdash"),
        ("TeX double hyphen dash", "a -- b", "double"),
        ("sentence starting with I", "Before. I computed it.", "starts with I"),
        ("filled color box", r"\begin{tcolorbox}x\end{tcolorbox}",
         "color box"),
        ("accent color on body text", r"\textcolor{accent}{x}",
         "accent color applied"),
    ]
    for name, needle, expect_msg in cases:
        _write(tex, clean.replace("Axial equilibrium", needle
                                  + " Axial equilibrium", 1))
        rc, out = _run_check(tex)
        expect("gate fails on %s" % name, rc == 1 and expect_msg in out)

    # 4a2. more box and color evasions
    extra = [
        ("starred color box", r"\begin{tcolorbox*}[colback=accent]x\end{tcolorbox*}", "color box"),
        ("declared color box", r"\DeclareTColorBox{note}{o}{colback=accent}", "color box"),
        ("undefined citation", r"\cite{gone}", "undefined"),
    ]
    for name, needle, expect_msg in extra:
        _write(tex, clean.replace("Axial equilibrium", needle + " Axial equilibrium", 1))
        rc, out = _run_check(tex)
        expect("gate fails on %s" % name, rc == 1 and expect_msg in out)

    # 4a3. a later colback key overrides the white background
    _write(tex, clean.replace("bottomrule=0.8pt,", "bottomrule=0.8pt, colback=accent,", 1))
    rc, out = _run_check(tex)
    expect("gate fails on a colback override", rc == 1 and "background is not white" in out)

    # 4a4. legitimate uses of TeX that must not trip the gate
    for name, needle in (
        ("a URL containing double hyphens", r"\url{http://x.test/a--b}"),
        ("black body text colour", r"\textcolor{black}{note}"),
    ):
        _write(tex, clean.replace("Axial equilibrium", needle + " Axial equilibrium", 1))
        rc, out = _run_check(tex)
        expect("legitimate %s still passes" % name, rc == 0)

    # 4b. a second accent definition is refused
    _write(tex, clean.replace("\\begin{document}",
                              "\\definecolor{accent}{HTML}{AABBCC}\n"
                              "\\begin{document}", 1))
    rc, out = _run_check(tex)
    expect("gate fails on a second accent definition", rc == 1)

    # 4c. an example without a Check paragraph is refused
    _write(tex, clean.replace("\\Verify\nA second route", "A second route", 1))
    rc, out = _run_check(tex)
    expect("gate fails on an example with no Check",
           rc == 1 and "Solution, Check, Final answer" in out)

    # 4d. a missing image file is refused
    _write(tex, clean.replace("{figures/bar.png}", "{figures/absent.png}", 1))
    rc, out = _run_check(tex)
    expect("gate fails on a missing image file",
           rc == 1 and "image files missing" in out)

    # 5. rendered text catches what the source check cannot see, because
    # the dash is assembled from a macro rather than written literally
    _write(tex, clean.replace("Axial equilibrium",
                              "\\mbox{Axial\\textemdash} equilibrium", 1))
    rc, out = _run_check(tex)
    expect("gate fails on a dash that only exists in the PDF",
           rc == 1 and ("rendered text" in out or "dash separators" in out))

    # 5b. legitimate prose and legitimate math must not false fail
    legit = clean.replace(
        "Axial equilibrium",
        "The worked example pattern holds when $a - b$ is used, "
        "and the stress strain curve is linear. Axial equilibrium", 1)
    _write(tex, legit)
    rc, out = _run_check(tex)
    expect("legitimate prose and math still pass", rc == 0)

    # 6. the figure embedding guard
    expect("image gap guard is silent when all embedded",
           image_gap(2, 2) is None and image_gap(1, 2) is None)
    expect("image gap guard fires when a figure is dropped",
           "missing from the PDF" in (image_gap(2, 1) or ""))

    # 7. two distinct figures are both counted in the PDF
    shutil.copy(os.path.join(SKILL_DIR, "sample", "figures", "demo_fbd.png"),
                os.path.join(work, "figures", "bar2.png"))
    two = clean.replace("\\end{document}",
                        "\\begin{center}\n\\includegraphics[width=0.3\\textwidth]"
                        "{figures/bar2.png}\n\\end{center}\n\\end{document}")
    _write(tex, two)
    rc, out = _run_check(tex)
    embedded, _pages = pdf_images(os.path.splitext(tex)[0] + ".pdf")
    expect("both distinct figures reach the PDF", rc == 0 and embedded >= 2)

    # 7b. the same figure twice must not trip the embedding guard
    dup = clean.replace("\\end{document}",
                        "\\begin{center}\n\\includegraphics[width=0.3\\textwidth]"
                        "{figures/bar.png}\n\\end{center}\n\\end{document}")
    _write(tex, dup)
    rc, out = _run_check(tex)
    expect("a repeated figure does not false fail", rc == 0)

    # 8. the scaffold guard and the tool guard
    rc = subprocess.run([sys.executable, os.path.abspath(__file__), "new",
                         "--course", "X", "--title", "Y",
                         "--out", os.path.join(SKILL_DIR, "inside")],
                        capture_output=True, text=True).returncode
    expect("new refuses to scaffold inside the skill", rc == 2)
    expect("required tools list is complete",
           set(REQUIRED_TOOLS) == {"tectonic", "pdftotext", "pdftoppm",
                                   "pdfimages"})

    bad = [n for n, ok in results if not ok]
    print("%d checks in %.0fs" % (len(results), time.time() - start))
    if bad:
        print("SELFTEST FAIL:", ", ".join(bad))
        return 1
    print("SELFTEST PASS, the gate bites on every rule it claims")
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new")
    n.add_argument("--course", required=True)
    n.add_argument("--title", required=True)
    n.add_argument("--theme", default="House")
    n.add_argument("--accent", default="3C5A6E")
    n.add_argument("--out", required=True)
    n.add_argument("--name", default="notes.tex")
    n.set_defaults(func=new)
    c = sub.add_parser("check")
    c.add_argument("tex")
    c.set_defaults(func=lambda a: check(a.tex))
    s = sub.add_parser("selftest")
    s.set_defaults(func=lambda a: selftest())
    args = ap.parse_args()
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
