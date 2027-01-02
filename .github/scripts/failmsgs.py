#!/usr/bin/env python3
"""Print every failing test's own message from a JUnit XML file.

2027-01-02: a diagnose log showed only "AssertionError at Foo.kt:382" - the
file and line, never the cause. Gradle keeps the real message in the XML
<failure>/<error> element, so it is printed here rather than inline in the
workflow: a heredoc inside the workflow's for loop broke bash (run 53277843234)
and a multi-line python -c broke the YAML block scalar (commit 8c4aba45).
"""
import sys
import xml.etree.ElementTree as ET


def main(paths):
    for path in paths:
        try:
            root = ET.parse(path).getroot()
        except Exception:
            continue
        for tc in root.iter("testcase"):
            for tag in ("failure", "error"):
                for fl in tc.findall(tag):
                    msg = " ".join(((fl.get("message") or "") + " " + (fl.text or "")).split())
                    print("FAILMSG " + tc.get("name", "?") + ": " + msg[:2000])


if __name__ == "__main__":
    main(sys.argv[1:])
