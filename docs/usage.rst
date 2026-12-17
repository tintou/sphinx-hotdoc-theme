Usage
=====

Install the theme and set it in ``conf.py``:

.. code-block:: python

   html_theme = "hotdoc"

Options
-------

``navbar_title``
   Text shown in the navbar (defaults to the project name).

``navbar_show_title``
   Set to ``false`` to show only the logo (``html_logo``) in the navbar.
   The title is always shown when no logo is configured.

``navbar_links``
   List of extra navbar links, see :doc:`guide/configuration`.

``default_mode``
   ``light``, ``dark`` or ``auto``.

``render_subpages``
   Show the "Subpages:" list on pages that have children (default ``true``).
   A page can override it with a ``render-subpages`` field, see
   :doc:`guide/configuration`.

``repo_url``
   Optional repository link, shown as an icon in the navbar. The icon is
   picked from the host name (GitHub, GitLab, or a generic git icon).

``repo_icon``
   Force the icon: ``github``, ``gitlab`` or ``git`` (default ``auto``).

Sub section
~~~~~~~~~~~

More text.
