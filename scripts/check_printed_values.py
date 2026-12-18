"""
check_printed_values.py

A fidelity check for a compiled FUTIA PDF, not a correctness check.
Register every number a worked example's solution or final answer
should print, per course, and this script confirms each one
actually appears somewhere in the compiled output text.

What it catches: a number that got dropped during an edit, a result
that silently disappeared when a section was rewritten.
What it cannot catch: a number that is present but wrong. Nothing
here recomputes the physics or the math; that is what the Check
paragraph's independent verification step is for. A clean run of
this script means nothing went missing, not that the document is
correct.

This generalizes the registry pattern from a real build (GET303
Engineering Economics): one file holding the expected literal values
per course, checked against the compiled PDF's extracted text after
every build. Keep this file, and the registry inside it, inside the
repo. A build dependency that lives outside the repo (a scratch
path, a temp file) is not reproducible from a clean checkout, which
is the failure this pattern exists to avoid as much as a missing
number is.

Usage:
    python3 check_printed_values.py path/to/document.pdf course-key

Extend APPENDIX_VALUES below per course before running. Register the
value exactly as it is typeset: "9.81" not "9.81 m/s^2" if the unit
is typeset separately, "6.895" not "6.895 MPa" if the table splits
the number and the unit into separate cells.
"""

import subprocess
import sys

APPENDIX_VALUES = {
    # One list per course or per document. Fill this in before the
    # first real build; it starts empty and waiting, same as the
    # original.
    "demo": ["6.895", "0.3048", "4.448"],
    "get301": [
        "150", "45", "122", "94", "66", "113.10", "5.196", "53.13",
        "33.69", "3.535", "54.74", "19.80", "4.4", "1250", "68",
        "5.66", "19", "11", "36",
    ],
}


def extract_text(pdf_path):
    result = subprocess.run(
        ["pdftotext", pdf_path, "-"], capture_output=True, text=True
    )
    if result.returncode != 0:
        raise RuntimeError(f"pdftotext failed on {pdf_path}: {result.stderr}")
    return result.stdout


def check(pdf_path, course_key):
    registry = APPENDIX_VALUES.get(course_key)
    if registry is None:
        print(f"No registry for '{course_key}'. Known keys: "
              f"{', '.join(APPENDIX_VALUES) or '(none yet)'}")
        return False
    text = extract_text(pdf_path)
    missing = [v for v in registry if v not in text]
    if missing:
        print(f"MISSING {len(missing)} of {len(registry)} registered value(s) "
              f"in {pdf_path}:")
        for m in missing:
            print(f"  - {m}")
        return False
    print(f"All {len(registry)} registered values for '{course_key}' found "
          f"in {pdf_path}.")
    return True


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 check_printed_values.py <pdf_path> <course_key>")
        sys.exit(1)
    ok = check(sys.argv[1], sys.argv[2])
    sys.exit(0 if ok else 1)
