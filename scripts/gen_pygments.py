"""Generate the light/dark Pygments stylesheet shipped with the theme.

Light uses the closest built-in style to Prism's default; dark is a
Prism "Tomorrow Night Eighties" palette (as used by hotdoc) mapped onto Pygments tokens.
"""
from pathlib import Path

from pygments.formatters import HtmlFormatter
from pygments.style import Style
from pygments.token import (
    Comment, Error, Generic, Keyword, Literal, Name, Number, Operator, Punctuation, String, Token,
)

OUT = Path(__file__).parent.parent / "src/sphinx_hotdoc_theme/theme/hotdoc/static/css/pygments-hotdoc.css"


class TomorrowNight(Style):
    background_color = "#2d2d2d"
    highlight_color = "#3a3a3a"
    styles = {
        Token: "#cccccc",
        Comment: "italic #999999",
        Punctuation: "#cccccc",
        Keyword: "#cc99cd",
        Operator: "#67cdcc",
        Operator.Word: "#cc99cd",
        Name.Tag: "#e2777a",
        Name.Attribute: "#e2777a",
        Name.Namespace: "#e2777a",
        Name.Function: "#f08d49",
        Name.Class: "#f8c555",
        Name.Constant: "#f8c555",
        Name.Builtin: "#cc99cd",
        Name.Variable: "#7ec699",
        Name.Decorator: "#cc99cd",
        Number: "#f08d49",
        Literal: "#f08d49",
        String: "#7ec699",
        String.Regex: "#7ec699",
        Generic.Deleted: "#e2777a",
        Generic.Inserted: "#7ec699",
        Generic.Heading: "bold #cccccc",
        Generic.Subheading: "bold #cccccc",
        Generic.Error: "#e2777a",
        Error: "#e2777a",
    }


parts = []
for mode, style in (("light", "lovelace"), ("dark", TomorrowNight)):
    css = HtmlFormatter(style=style).get_style_defs(f'[data-bs-theme="{mode}"] .highlight')
    parts.append(f"/* {mode} */\n{css}\n")
OUT.write_text("".join(parts))
