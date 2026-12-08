import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

if not (BASE_DIR / "data").exists():
    if (BASE_DIR.parent / "data").exists():
        BASE_DIR = BASE_DIR.parent
    elif (BASE_DIR.parent.parent / "data").exists():
        BASE_DIR = BASE_DIR.parent.parent

DATA_DIR = BASE_DIR / "data"
DATA_INPUT = DATA_DIR / "input"
REVIEWS_DIR = DATA_DIR / "reviews"
REPORTS_DIR = DATA_DIR / "reports"

DEFAULT_SARIF = None
SARIF_PATH = None

ALLOWED_VERDICTS = ("P0", "P1", "P2", "NA", "FP", "Need_analysis")

