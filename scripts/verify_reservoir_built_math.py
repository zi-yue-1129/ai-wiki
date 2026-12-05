#!/usr/bin/env python3
"""Check exact reservoir display equations in the actual MkDocs build."""
from pathlib import Path
from html.parser import HTMLParser
import argparse
import re

PAGE = Path("theory/paradigms/continual/replay-and-memory")
BODIES = (
    r"\frac{K}{t-1}\left(1-\frac1t\right)=\frac Kt.",
    r"\mathbb E[C_c(t)]=K\frac{N_c(t)}t,\qquad"
    r"\Pr(C_c(t)=0)=\frac{\binom{t-N_c(t)}K}{\binom tK},",
)


def compact(text):
    return re.sub(r"\s+", "", text)


class DisplayMath(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.capture = False
        self.parts = []
        self.blocks = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if tag == "div" and "arithmatex" in dict(attrs).get("class", "").split():
            if self.capture:
                raise ValueError("Nested display math")
            self.capture = True
            self.parts = []

    def handle_data(self, data):
        if self.capture:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "div" and self.capture:
            self.blocks.append(compact("".join(self.parts)))
            self.capture = False


def verify(html, label):
    blocks = DisplayMath(html).blocks
    for body in BODIES:
        expected = r"\[" + compact(body) + r"\]"
        if blocks.count(expected) != 1:
            raise ValueError(f"{label}: expected exactly one display: {expected}")
        print(f"{label}: confirmed built div.arithmatex {expected}")
    return len(BODIES)


def self_test():
    valid = "".join(
        '<div class="arithmatex">\\[' + body + '\\]</div>'
        for body in BODIES
    )
    assert verify(valid, "parser positive control") == 2
    bad_inputs = (
        valid.replace('<div class="arithmatex">', "<p>").replace("</div>", "</p>"),
        valid + valid,
        valid.replace(r"\frac{K}{t-1}", r"\frac{K}{t}"),
    )
    for bad in bad_inputs:
        try:
            verify(bad, "parser negative control")
        except ValueError:
            continue
        raise AssertionError("Invalid display accepted")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site-dir", type=Path, default=Path("site"))
    args = parser.parse_args()
    self_test()
    for lang, prefix, suffix in (("en", "", ""), ("zh-TW", "zh-TW", ".zh-TW")):
        source = Path("docs") / PAGE / f"index{suffix}.md"
        text = source.read_text(encoding="utf-8")
        if re.search(r"(?m)^\s*\$\s*$", text):
            raise ValueError(f"{source}: lone dollar delimiter")
        html_path = args.site_dir / prefix / PAGE / "index.html"
        verify(html_path.read_text(encoding="utf-8"), lang + ": " + str(html_path))
    print("Verified four reservoir display equations in the built bilingual pages.")


if __name__ == "__main__":
    main()
