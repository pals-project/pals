# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Particle Accelerator Language Standard (PALS)'
copyright = '2025, under CC-BY 4.0 License'
author = 'The PALS team'

# The version of the PALS standard that these documents describe. It is written into the text
# as {{ pals_version }}, so bumping the standard's version needs only this line changed.
release = '0.1.0'
version = release

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['myst_parser', 'sphinx_design', 'sphinxcontrib.bibtex', 'sphinxcontrib.cairosvgconverter', 'sphinx_copybutton']
myst_enable_extensions = ["colon_fence", "amsmath", "attrs_block", "substitution"]
myst_substitutions = {"pals_version": release}
numfig = True

templates_path = ['_templates']
bibtex_bibfiles = ['bibliography.bib']

# exclude_patterns is set to get around bug in referencing figures in included files.
# See <https://github.com/sphinx-doc/sphinx/issues/9779> for some details.

exclude_patterns = ['parameters']

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_book_theme'
html_theme_options = {
    "show_toc_level": 1,     # levels of TOC items in the right sidebar (in-page TOC)
    "show_navbar_depth": 3,  # levels of TOC items in the left sidebar
    "collapse_navbar": False,
    "repository_url": "https://github.com/pals-project/pals",
    "use_repository_button": True,
    "logo": {
        "image_light": "_static/pals-logo-light.png",
        "image_dark": "_static/pals-logo-dark.png",
        "alt_text": "Particle Accelerator Language Standard (PALS)",
    },
}
html_static_path = ['_static']

# Show only the logo in the top-left of the sidebar (replaces the title text).
html_title = ""

# Route the theme search box to Read the Docs' server-side search.
# See _static/rtd-search-override.js for details.
html_js_files = ['rtd-search-override.js']

# Backdrops for the logo gallery on the Logos page (see _static/logos.css).
# Site-wide style tweaks (see _static/custom.css).
html_css_files = ['logos.css', 'custom.css']
