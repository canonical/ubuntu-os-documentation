import datetime
import os
import sys
import textwrap
import yaml

sys.path.insert(0, os.path.dirname(__file__))

"""
Configuration for the Sphinx documentation builder.

All configuration specific to your project should be done in this file.

A complete list of built-in Sphinx configuration values:
- https://www.sphinx-doc.org/en/master/usage/configuration.html

The Sphinx Stack uses the Canonical Sphinx theme to keep all documentation consistent and on brand:
- https://github.com/canonical/canonical-sphinx
"""

#######################
# Project information #
#######################

# Project name
project = "Ubuntu OS"

# Author name; used in the default copyright statement in the page footer
author = "Canonical Ltd."

# The year in the copyright statement
copyright = f"{datetime.date.today().year}"

# Sidebar documentation title
# To disable the title, set it to an empty string.
html_title = project + " documentation"

# Documentation website URL
ogp_site_url = "https://documentation.ubuntu.com/ubuntu-os/latest/"

# Preview name of the documentation website
ogp_site_name = project

# Preview image URL
ogp_image = "https://assets.ubuntu.com/v1/cc828679-docs_illustration.svg"

# Tell the Open Graph extension to use the standard HTML meta description
ogp_enable_meta_description = True

# Product favicon; shown in bookmarks, browser tabs, etc. Only uncomment if you need a custom favicon.
# html_favicon = "_static/favicon.png"

# Dictionary of values to pass into the Sphinx context for all pages:
# https://www.sphinx-doc.org/en/master/usage/configuration.html#confval-html_context
html_context = {
    # Product page URL; can be different from product docs URL
    "product_page": "ubuntu.com",

    # Product tag image; the orange part of your logo, shown in the page header
    # 'product_tag': '_static/tag.png',

    # Your Discourse instance URL
    # NOTE: If set, adding ':discourse: 123' to an .rst file will add a link to Discourse topic 123 at the bottom of the page.
    "discourse": "https://discourse.ubuntu.com",

    # Your Mattermost channel URL
    # "mattermost": "",

    # Your Matrix channel URL
    "matrix": "https://matrix.to/#/#community:ubuntu.com",

    # Your documentation GitHub repository URL.
    # If set, links for viewing the documentation source files and creating GitHub issues are added at the bottom of each page.
    "github_url": "https://github.com/canonical/ubuntu-os-documentation",

    # Docs branch in the repo; used in links for viewing the source files
    "repo_default_branch": "main",

    # Docs location in the repo; used in links for viewing the source files
    "repo_folder": "/docs/",

    # TODO: To enable or disable the Previous / Next buttons at the bottom of pages
    # Valid options: none, prev, next, both
    # "sequential_nav": "both",

    # TODO: To enable listing contributors on individual pages, set to True
    "display_contributors": False,

    # Required for feedback button
    "github_issues": "enabled",

    # Passes the top-level 'author' value to the theme
    "author": author,

    # Documentation license information
    # For the name, we recommend using the standard shorthand identifier from https://spdx.org/licenses
    "license": {
        "name": "CC-BY-SA-4.0",
        # TODO: Link directly to your project's license statement.
        "url": "",
    },

    # Links for the "Ubuntu docs" dropdown in the site header
    "ubuntu_docs": [
        {"title": "Ubuntu release notes",  "url": "https://documentation.ubuntu.com/release-notes/"},
        {"title": "Ubuntu security",       "url": "https://documentation.ubuntu.com/security/"},
        {"title": "Ubuntu on WSL",         "url": "https://documentation.ubuntu.com/wsl/latest/"},
        {"title": "Ubuntu for developers", "url": "https://documentation.ubuntu.com/ubuntu-for-developers/"},
        {"title": "Ubuntu project",        "url": "https://ubuntu.com/project/docs"},
        {"title": "Ubuntu Pro",            "url": "https://documentation.ubuntu.com/pro/"},
    ],
}

# To enable the edit button on pages, uncomment and change the link to a  public repository on GitHub or Launchpad.
html_theme_options = {
    "source_edit_link": "https://github.com/canonical/ubuntu-os-documentation",
}

# Project slug
# If your documentation is hosted on https://documentation.ubuntu.com/,  uncomment and set to the RTD slug.
slug = "ubuntu-os"

# By default, the documentation includes a feedback button at the top.
# We disable it because we have a custom feedback button that works with our issue template.
disable_feedback_button = True


#######################
# Sitemap configuration: https://sphinx-sitemap.readthedocs.io/
#######################

# Use RTD canonical URL to ensure duplicate pages have a specific canonical URL

# html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "/")
rtd_version = f"{os.environ.get('READTHEDOCS_VERSION', 'local')}"
rtd_language = f"{os.environ.get('READTHEDOCS_LANGUAGE', 'local')}"
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "/")

# sphinx-sitemap uses html_baseurl to generate the full URL for each page:
#sitemap_url_scheme = '{link}'

# This was used before the domain migration:
sitemap_url_scheme = "{version}{link}"

# Include `lastmod` dates in the sitemap:
sitemap_show_lastmod = True

# TODO: Exclude pages that aren't user-facing from the sitemap (e.g., module pages generated by autodoc).
# Pages excluded from the sitemap:
sitemap_excludes = [
    "404/",
    "genindex/",
    "search/",
    "_tags/",
    # For some reason, the sitemap featured these malformed elements. Note the double en:
    # https://ubuntu.com/desktop/docs/en/latest/en/_tags/remote-access/
    "en/_tags/",
]

sitemap_filename = "doc-sitemap.xml"

#######################
# Template and asset locations
#######################

html_static_path = ["_static"]
templates_path = ["_templates"]

#############
# Redirects #
#############

# To set up redirects to external projects:
# https://documatt.gitlab.io/sphinx-reredirects/usage.html
# For example: "explanation/old-name.html": "../how-to/prettify.html",

# NOTE: If undefined, set to None, or empty, the sphinx_reredirects extension will be disabled.
redirects = {
    "how-to/containers/lxc-containers": "https://linuxcontainers.org/lxc/documentation/",
    "reference/backups/basic-backup-shell-script": "https://discourse.ubuntu.com/t/basic-backup-shell-script/36419"
}

# Add redirects to the 'redirects.txt' file
# https://sphinxext-rediraffe.readthedocs.io/en/latest/

# To set up redirects in the Read the Docs project dashboard:
# https://docs.readthedocs.io/en/stable/guides/redirects.html

rediraffe_branch = "main"
rediraffe_redirects = "redirects.txt"

# Strips '/index.html' from destination URLs when building with 'dirhtml'
rediraffe_dir_only = True

############################
# sphinx-llm configuration #
############################

# This description is included in llms.txt to provide some initial context for your
# product docs.
# TODO: Add a description in the form "This is the documentation for <product name>,
# <first sentence of home page>".
llms_txt_description = textwrap.dedent(
    """\
    This is the documentation for Ubuntu, an open-source operating system powering millions of PCs, laptops, and servers around the world.
    """
)

# This makes `sphinx-llm` wait until the primary build finishes before starting its markdown subprocess, preventing a race condition with `sphinx-tags`.
llms_txt_build_parallel = False

# The base URL for references built by sphinx-markdown-builder.
if os.environ.get("READTHEDOCS"):
    markdown_http_base = html_baseurl

###########################
# Link checker exceptions #
###########################

# A regex list of URLs that are ignored by 'make linkcheck'
linkcheck_ignore = [
    "http://127.0.0.1:8000",
    "https://github.com",
    # The link checker tries to treat the part after # as an anchor and fails.
    "https://matrix.to/.*",
    "https://example.com",
    # SourceForge domains often block linkcheck
    "https://.*\.sourceforge\.(net|io)/.*",
    # Rate-limited domains that cause delays
    "http://www\.gnu\.org/software/.*",
    "https://github\.com/.*/blob/.*",
    "http://127.0.0.1:8000",
    "https://manpages.ubuntu.com/*",
    "https://calendar.google.com/*",
    "http://localhost:3000",
    "http://prometheus:9090",
    "http://dnssec-failed.org",
    "https://dev.mysql.com/*",
    "https://en.wikipedia.org/*",
    "https://en.wikibooks.org/",
    "https://matrix.to/#/*",
    "https://linux.die.net/*",
    "https://www.mysql.com/*",
    "https://www.youtube.com/*",
    "https://www.icann.org/*",
    "https://www.java.com/*",
    "https://wiki.samba.org/*",
    "https://github.com/*",
    "https://gitlab.com/*",
    "https://www.samba.org/*",
    "https://www.freedesktop.org/*",
    "https://community.openvpn.net/*",
    "https://openvpn.net/*",
    "https://krbdev.mit.edu/*",
    "https://www.cyberciti.biz/*",
    "https://nfs.sourceforge.net/*",
    "https://sourceforge.net/*",
    "https://ubuntu.com/blog/*",
    "https://help.ubuntu.com/*",
    "https://git.launchpad.net/*",
    "https://linuxcontainers.org/*",
    "https://wiki.syslinux.org/*",
    "https://www.openstack.org/*",
    "https://web.archive.org/web/20241130024605/http://networktimesecurity.org/",
    "https://www.intel.com/*",
    "https://www.packtpub.com/*",
    "https://www.redbooks.ibm.com/*",
    "http://www.gnu.org/software/*",
    "https://github.com./*",
    "https://ubuntu.com/*",
    "https://docs.ubuntu.com/*",
    "https://snapcraft.io/*",
    "https://people.freedesktop.org/*",
    "https://www.squid-cache.org/Doc/config/",
    "https://tunnelblick.net/*",
    "https://graylog.org/",
    "https://www.dedoimedo.com/computers/crash-analyze.html",
    "https://askubuntu.com/*",
    "https://docs.aws.amazon.com/*",
    "https://docs.nvidia.com/*",
    "https://docs.amd.com/*",
    "https://www.rapid7.com/products/siem/*",
    "https://gitlab.freedesktop.org/*",
    "https://www.markdownguide.org/*",
]

# A regex list of URLs where anchors are ignored by 'make linkcheck'
linkcheck_anchors_ignore_for_url = [r"https://github\.com/.*"]

# Give linkcheck multiple tries on failure
linkcheck_timeout = 15
linkcheck_retries = 2

# Number of parallel workers for linkcheck (default is 5)
# Higher values work well for network I/O-bound tasks
linkcheck_workers = 20


########################
# Configuration extras #
########################

# Custom MyST syntax extensions; see
# https://myst-parser.readthedocs.io/en/latest/syntax/optional.html
# NOTE: By default, the following MyST extensions are enabled:
#   - substitution
#   - deflist
#   - linkify

myst_enable_extensions = {
    "colon_fence",
    "dollarmath",
    "tasklist",
    "fieldlist",
    "substitution",
    "html_admonition",
}

# Custom Sphinx extensions; see
# https://www.sphinx-doc.org/en/master/usage/extensions/index.html
extensions = [
# Included in the Starter Pack
# ----------------------------
    "canonical_sphinx", # REQUIRED for the Starter Pack
    "notfound.extension",
    "sphinx_design",
    "sphinx_reredirects",
#    "sphinx_tabs.tabs",
    "sphinxcontrib.jquery",
    "sphinxext.opengraph",
    "sphinx_config_options",
    "sphinx_contributor_listing",
    "sphinx_filtered_toctree",
    "sphinx_llm.txt",
    "sphinx_related_links",
    "sphinx_roles",
    "sphinx_terminal",
    "sphinx_ubuntu_images",
#    "sphinx_youtube_links",
    "sphinxcontrib.cairosvgconverter",
    "sphinx_last_updated_by_git",
    "sphinx.ext.intersphinx",
    "sphinx_sitemap",
# Custom extensions in this project
# ---------------------------------
    "myst_parser",
    "sphinx_tags",
    "sphinx.ext.extlinks",
    "hoverxref.extension",
    "sphinxext.rediraffe",
    "sphinxcontrib.mermaid",
    "sphinx_copybutton",
    "sphinx_structured_toc",
# Local extensions
# -----------------
    "_toctree_patch",
]

# Excludes files or directories from processing
exclude_patterns = [
    "doc-cheat-sheet*",
    ".venv*",
    "_dev*",
    "_build",
    ".github/*.md",
    "README.md",
]

# Adds custom CSS files, located remotely or in 'html_static_path'.
html_css_files = [
    # For Google Analytics:
    # "https://assets.ubuntu.com/v1/d86746ef-cookie_banner.css",
    "cookie-banner.css",
    # GitHub issue template linked to feedback button
    "css/github_issue_links.css",
    "css/header.css",
    "css/custom.css",
    "css/footer.css",
    "css/furo_colors.css",
]

# Adds custom JavaScript files, located remotely or in 'html_static_path'.
html_js_files = [
    # For Google Analytics:
    # "https://assets.ubuntu.com/v1/287a5e8f-bundle.js",
    "js/bundle.js",
    # GitHub issue template linked to feedback button
    "js/github_issue_links.js",
    "js/overwrite_links.js",
    "js/url_overwrite.js",
    "js/footer.js",
]

# Feedback button at the top; enabled by default
# TODO: Disable the button if your project is unsuitable for public feedback.
# disable_feedback_button = True

myst_heading_anchors = 3

source_suffix = {
    ".md": "markdown",
}
# Suppress specific warnings
suppress_warnings = [
    'myst.glossary',  # Suppress glossary-related warnings from MyST parser
]

#########################
# Manpages auto-linking #
#########################

# To enable manpage links, uncomment and replace {codename} with required release, preferably an LTS release (e.g. noble). Do *not* substitute {section} or {page}; these will be replaced by sphinx at build time
# NOTE: If set, adding ':manpage:' to an .rst file adds a link to the corresponding man section at the bottom of the page.

stable_distro = "resolute"

manpages_url = (
    "https://manpages.ubuntu.com/manpages/"
    + stable_distro
    + "/man{section}/{page}.{section}.html"
)


# Specifies a reST snippet to be prepended to each .rst file
# This defines a :center: role that centers table cell content.
# This defines a :h2: role that styles content for use with PDF generation.
rst_prolog = """
.. role:: center
   :class: align-center
.. role:: h2
    :class: hclass2
.. role:: woke-ignore
    :class: woke-ignore
.. role:: vale-ignore
    :class: vale-ignore
"""

# Appends extra markup to the end of every document written in reST
rst_epilog = """
.. include:: /reuse/links.txt
.. include:: /reuse/substitutions.txt
"""

# Workaround for substitutions.yaml

if os.path.exists("./reuse/substitutions.yaml"):
    with open("./reuse/substitutions.yaml", "r") as fd:
        myst_substitutions = yaml.safe_load(fd.read())

# Prevent copying of continuation prompts in code blocks
copybutton_selector = "span.copybutton, div:not(.terminal-code) > div.highlight > pre"
copybutton_prompt_text = "> |"
copybutton_prompt_is_regexp = True

# Configure hoverxref options
hoverxref_role_types = {
    "term": "tooltip",
}
hoverxref_roles = ["term",]

# Allow for use of link substitutions
extlinks = {
    "lpsrc": ("https://launchpad.net/ubuntu/+source/%s", "%s"),
    "lpbug": ("https://bugs.launchpad.net/bugs/%s", "LP: #%s"),
    "matrix": ("https://matrix.to/#/#%s:ubuntu.com", "#%s:ubuntu.com"),
}

# Configuration for Intersphinx projects

intersphinx_mapping = {
    "server": ("https://ubuntu.com/server/docs/", None),
    "security": ("https://documentation.ubuntu.com/security/", None),
    "hw": ("https://documentation.ubuntu.com/hardware-support/", None),
    "snapcraft": ("https://snapcraft.io/docs/", None),
    "core": ("https://documentation.ubuntu.com/core/", None),
    "developers": ("https://ubuntu.com/developers/docs/", None),
    "project": ("https://documentation.ubuntu.com/project/", None),
    "release-notes": ("https://documentation.ubuntu.com/release-notes/", None),
}

# Turn on and configure tags.
# Documentation: https://sphinx-tags.readthedocs.io/
tags_create_tags = True
tags_extension = ["md", "rst"]
tags_intro_text = "Topics:"
tags_page_title = "Topic"
tags_page_header = "With this topic"
tags_index_head = "Topics"
tags_overview_title = "Topics"
tags_create_badges = True
# tags_badge_colors = {
#    "*": "light",  # Used as a default value
# }

# Override canonical_sphinx extension defaults
# The canonical_sphinx extension sets html_copy_source = False by default.
# We need to enable it for "View page source" links to work.
html_copy_source = True
html_show_sourcelink = True

# Force html_copy_source to be True after all extensions have loaded
def force_copy_source(app, config):
    """Override canonical_sphinx's html_copy_source setting."""
    config.html_copy_source = True
    config.html_show_sourcelink = True

def setup(app):
    """Custom setup to ensure source files are copied."""
    app.connect('config-inited', force_copy_source)

