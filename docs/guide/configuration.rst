:short-description: Theme options and light/dark mode settings.

Configuration
=============

Theme options go in ``html_theme_options``:

.. code-block:: python

   html_theme_options = {
       "navbar_title": "My Project",
       "default_mode": "auto",
       "repo_url": "https://github.com/me/project",
   }

Modes
-----

``auto`` follows the operating system preference; the navbar button stores an
explicit choice in ``localStorage``.

.. important:: Slate and Lumen are swapped as whole stylesheets, so there is no flash on load.

Short descriptions
------------------

Add a ``short-description`` field at the very top of a page, before its title,
and it is shown next to the page's link in its parent's "Subpages:" list:

.. code-block:: rst

   :short-description: Install the theme from PyPI or from source.

   Installation
   ============

Hiding the subpages list
------------------------

The "Subpages:" list can be turned off for a single page with a
``render-subpages`` field at the top of the page, or for all pages with the
``render_subpages`` theme option:

.. code-block:: rst

   :render-subpages: false

   Guide
   =====

Page options
------------

Besides ``short-description`` and ``render-subpages``, two more hotdoc page
options are available as fields at the top of a page:

``full-width``
   ``true`` renders the page over the full width, without the sidebar and the
   page table of contents.

``title``
   Overrides the title used in the browser title bar and in the parent page's
   "Subpages:" list. The heading in the page body is unchanged.

Navbar
------

Extra links go in ``navbar_links``, as ``(title, url)`` pairs. A dict with a
``children`` list makes a dropdown:

.. code-block:: python

   html_theme_options = {
       "navbar_links": [
           ("Home", "https://example.org/"),
           ("Download", "https://example.org/download"),
           {"title": "Docs", "children": [
               ("Manual", "https://example.org/manual"),
               ("API", "https://example.org/api"),
           ]},
       ],
   }

The navbar shows ``navbar_title`` (or the project name) and an optional repository icon.
To use an icon instead of the text, set ``html_logo`` in ``conf.py`` and
``"navbar_show_title": False`` in ``html_theme_options``.
