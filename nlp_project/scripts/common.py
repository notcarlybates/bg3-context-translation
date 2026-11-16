"""Shared helpers for the NLP scripts: raw data location, column names, loader."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RAW = REPO_ROOT / "data" / "raw" / "BG3_EN-KO_Bilingual.xlsx"
SHEET = "EN-KO 대조"

# Raw column name -> short name used in code.
COLUMNS = {
    "번호": "no",
    "contentuid (핸들)": "handle",
    "EN 버전": "en_ver",
    "KO 버전": "ko_ver",
    "English": "en",
    "Korean": "ko",
    "상태": "status",
}

# Values of the status column.
STATUS_TRANSLATED = "번역됨"
STATUS_NO_KOREAN = "한국어 없음"
STATUS_SAME_AS_EN = "영문과 동일"
STATUS_VERSION_DIFF = "버전 다름"


def load_raw(path: str | Path = DEFAULT_RAW) -> pd.DataFrame:
    """Load the raw EN-KO sheet with short column names.

    Accepts the .xlsx export or a .csv export of the same sheet. Every text
    cell is kept as a string and empty cells become "", so game strings such
    as "None" or "N/A" are not turned into missing values.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Raw data not found at {path}. Put the export under data/raw/ "
            "(git-ignored) or pass the path explicitly."
        )
    if path.suffix.lower() == ".csv":
        df = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    else:
        df = pd.read_excel(path, sheet_name=SHEET, dtype=str, keep_default_na=False)

    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Expected columns not found: {missing}. Got: {list(df.columns)}")

    df = df[list(COLUMNS)].rename(columns=COLUMNS).fillna("")
    df["no"] = df["no"].astype(int)
    return df
