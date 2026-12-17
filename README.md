# sphinx-hotdoc-theme

A Sphinx theme mimicking the [hotdoc](https://hotdoc.github.io/) default theme, built on
Bootstrap 5.3 with the Bootswatch [Lumen](https://bootswatch.com/lumen/) (light) and
[Slate](https://bootswatch.com/slate/) (dark) themes.

Features: navbar with project name, left navigation tree, right "On this page" TOC with
scrollspy, light/dark toggle that follows the OS preference.

## Usage

```
pip install sphinx-hotdoc-theme
```

```python
# conf.py
html_theme = "hotdoc"
html_theme_options = {
    "navbar_title": "",      # defaults to the project name
    "navbar_show_title": True,  # set False to show only html_logo
    "default_mode": "auto",  # auto | light | dark
    "navbar_links": [],      # [("Title", "https://...")]; see docs for dropdowns
    "render_subpages": True, # default for the "Subpages:" list
    "repo_url": "",          # optional repository icon link (GitHub, GitLab, ...)
    "repo_icon": "auto",     # auto | github | gitlab | git
    "nosidebar": False,
    "sidebar_collapse": True,  # only expand the current branch (much faster on big sites)
    "sidebar_maxdepth": -1,    # limit the sidebar tree depth, -1 for unlimited
}
```

## Using it from Meson

The repository ships a `meson.build`. As a subproject (e.g. via a wrap file) it exposes
`sphinx_hotdoc_theme_dep`, whose `python_path` variable can be put in `PYTHONPATH` when running
`sphinx-build`, with `extensions = ["sphinx_hotdoc_theme"]` and `html_theme = "hotdoc"` in `conf.py`:

```meson
theme = dependency('sphinx-hotdoc-theme', fallback: ['sphinx-hotdoc-theme', 'sphinx_hotdoc_theme_dep'])
sphinx_env = environment({'PYTHONPATH': theme.get_variable('python_path')})
```

`meson install` also installs the package into the Python site-packages directory.

## Copy button

[sphinx-copybutton](https://sphinx-copybutton.readthedocs.io/) is supported: add
`"sphinx_copybutton"` to `extensions` and its button is styled with the theme colours
in both light and dark modes.

## GObject API docs

[sphinx-gobject-domain](https://github.com/tintou/sphinx-gobject-domain) output (`gobject:*`
directives) is styled like hotdoc's API pages: signature blocks, `name – description` parameter
lists, class headings and muted annotations. See the demo's "GObject API" page.

## Development

```
npm install
npm run build                       # compile scss/ into theme static/css, copy bootstrap JS
python scripts/gen_pygments.py   # regenerate Pygments light/dark CSS
pip install -e . && sphinx-build docs docs/_build
```

Built CSS/JS are committed so that Python installs need no Node toolchain.

## Demo

The `docs/` project is a live demo, published to GitHub Pages by
`.github/workflows/pages.yml` on every push to `main` (enable Pages with the
"GitHub Actions" source in the repository settings).
