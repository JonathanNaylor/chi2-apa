import os

project = "chi2-apa"
author = "Jonathan Naylor, The Academic Papers UK"
copyright = "2026, Jonathan Naylor, The Academic Papers UK"

extensions = ["myst_parser", "sphinx.ext.doctest"]
html_theme = "furo"
html_title = "chi2-apa"
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "")
doctest_global_setup = "from chi2_apa import chi2_apa"
myst_enable_extensions = ["deflist"]
