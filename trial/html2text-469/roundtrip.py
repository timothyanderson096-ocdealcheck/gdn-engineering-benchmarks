"""Check whether GitHub-flavored Markdown renders the original table data."""
import json
from pathlib import Path
import subprocess
import sys
from html.parser import HTMLParser

sys.path.insert(0, str(Path.cwd()))
from html2text import HTML2Text


class Rows(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.cell = None

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.rows.append([])
        if tag in ("td", "th"):
            self.cell = []

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.rows[-1].append("".join(self.cell))
            self.cell = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)


cases = [
    ("control", "alpha", "alpha"),
    ("plain-pipe", "a | b", "a | b"),
    ("entity-pipe", "a &#124; b", "a | b"),
    ("bold-pipe", "<strong>a | b</strong>", "a | b"),
    ("inline-code", "<code>a|b</code>", "a|b"),
    ("consecutive-pipes", "a||b", "a||b"),
    ("two-cells-with-pipes", "left|right", "left|right"),
    ("header-pipe", "alpha", "alpha"),
    ("one-backslash", r"a \| b", r"a \| b"),
    ("two-backslashes", r"a \\| b", r"a \\| b"),
]
def render(markdown):
    if "--cmark-gfm" in sys.argv[1:]:
        from cmarkgfm import github_flavored_markdown_to_html
        return github_flavored_markdown_to_html(markdown)
    return subprocess.run(["pandoc", "--from=gfm", "--to=html5"], input=markdown,
                          text=True, capture_output=True, check=True).stdout


failures = 0
for padded in (False, True):
    for name, html, value in cases:
        header = "field|name" if name == "header-pipe" else "expr"
        last = "sec|ond" if name == "two-cells-with-pipes" else "plain"
        source = (f"<table><tr><th>{header}</th><th>note</th></tr>"
                  f"<tr><td>{html}</td><td>{last}</td></tr></table>")
        h = HTML2Text()
        h.body_width = 0
        h.pad_tables = padded
        md = h.handle(source)
        rendered = render(md)
        parsed = Rows()
        parsed.feed(rendered)
        expected = [[header, "note"], [value, last]]
        ok = parsed.rows == expected
        failures += not ok
        print(json.dumps(dict(case=name, pad_tables=padded, passed=ok,
                              expected=expected, actual=parsed.rows, markdown=md)))
print(json.dumps(dict(cases=len(cases)*2, failed=failures, passed=len(cases)*2-failures)))
raise SystemExit(bool(failures))
