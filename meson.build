project(
  'sphinx-hotdoc-theme',
  version: '0.1.0',
  meson_version: '>= 0.64.0',
)

py = import('python').find_installation(pure: true)

# Installs the Python package together with the theme templates and the
# prebuilt CSS/JS/fonts, so ``html_theme = 'hotdoc'`` works for the installed
# interpreter.
install_subdir(
  'src/sphinx_hotdoc_theme',
  install_dir: py.get_install_dir(),
  exclude_directories: ['__pycache__'],
)

# Projects using this as a subproject can put ``python_path`` in PYTHONPATH (or
# sys.path in conf.py) and add ``sphinx_hotdoc_theme`` to their extensions,
# without installing anything.
sphinx_hotdoc_theme_dep = declare_dependency(
  variables: {
    'python_path': meson.current_source_dir() / 'src',
    'theme_path': meson.current_source_dir() / 'src' / 'sphinx_hotdoc_theme' / 'theme',
  },
)
meson.override_dependency('sphinx-hotdoc-theme', sphinx_hotdoc_theme_dep)
