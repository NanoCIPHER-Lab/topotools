# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'TopoTools'
copyright = '2026, Axel Kohlmeyer'
author = 'Axel Kohlmeyer'
release = '1.10'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ['_templates']
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'furo'
master_doc = 'index'
html_static_path = ["_static"]
html_logo = "_static/TopoTools-logo.png"
html_css_files = ['custom.css']
html_theme_options = {
    "sidebar_hide_name": True,
}
