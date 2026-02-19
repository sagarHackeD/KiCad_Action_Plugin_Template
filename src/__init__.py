"""KiCad Plugin: Place By Schematic Recursive"""

import traceback
from pathlib import Path


LOG_FILE = Path(__file__).resolve().parent / "error.log"

try:
    from .template import Template
    Template().register()

except Exception:
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write(traceback.format_exc())
        f.write("\n\n")
