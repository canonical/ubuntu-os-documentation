import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "docs" / "_ext"))

project = "Submenu captions fixture"
root_doc = "index"
source_suffix = {".md": "markdown"}
extensions = ["myst_parser", "canonical_sphinx"]
if os.environ.get("SUBMENU_CAPTIONS_DISABLE") != "1":
    extensions.append("submenu_captions")
exclude_patterns = ["_build"]
