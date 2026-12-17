import os
import sys

sys.path.insert(0, os.path.abspath("."))

project = "Hotdoc Theme Demo"
copyright = "2026, sphinx-hotdoc-theme contributors"
extensions = ["sphinx.ext.autodoc", "sphinx_gobject_domain", "sphinx_copybutton"]
html_theme = "hotdoc"
html_theme_options = {
    "repo_url": "https://github.com/tintou/sphinx-hotdoc-theme",
    "navbar_links": [
        ("Hotdoc", "https://hotdoc.github.io/"),
        {
            "title": "Resources",
            "children": [
                ("Sphinx", "https://www.sphinx-doc.org/"),
                ("Bootswatch", "https://bootswatch.com/"),
            ],
        },
    ],
}
pygments_style = "lovelace"
