"""Sphinx theme mimicking the hotdoc default theme, built on Bootstrap 5.3."""

from pathlib import Path
from urllib.parse import urlparse

__version__ = "0.1.0"


_FALSE = ("false", "no", "0", "off")


def _flag(value, default):
    if value is None:
        return default
    return str(value).strip().lower() not in _FALSE


_FORGES = {"github": "GitHub", "gitlab": "GitLab", "git": "Repository"}


def _forge(url, icon):
    """Pick the navbar icon for a repository URL (github, gitlab or generic git)."""
    if icon in _FORGES:
        return icon
    host = urlparse(url).hostname or ""
    for name in ("github", "gitlab"):
        if name in host:
            return name
    return "git"


def _page_context(app, pagename, templatename, context, doctree):
    """Expose the direct children of a page's toctree as ``hd_subpages``."""
    env = app.builder.env
    subpages = []
    for child in env.toctree_includes.get(pagename, []):
        title = env.titles.get(child)
        if title is None:
            continue
        subpages.append(
            {
                "title": env.metadata.get(child, {}).get("title") or title.astext(),
                "link": app.builder.get_relative_uri(pagename, child),
                "description": env.metadata.get(child, {}).get("short-description", ""),
            }
        )
    meta = env.metadata.get(pagename, {})
    if not _flag(meta.get("render-subpages"), _flag(context.get("theme_render_subpages"), True)):
        subpages = []
    context["hd_subpages"] = subpages
    context["hd_full_width"] = _flag(meta.get("full-width"), False)
    if meta.get("title"):
        context["title"] = meta["title"]

    url = context.get("theme_repo_url") or ""
    if url:
        forge = _forge(url, context.get("theme_repo_icon", "auto"))
        context["hd_repo"] = {"url": url, "forge": forge, "name": _FORGES[forge]}


def setup(app):
    app.connect("html-page-context", _page_context)
    app.add_html_theme("hotdoc", str(Path(__file__).parent / "theme" / "hotdoc"))
    return {"version": __version__, "parallel_read_safe": True, "parallel_write_safe": True}
