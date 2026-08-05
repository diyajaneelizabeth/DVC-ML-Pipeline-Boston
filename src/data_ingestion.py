"""
Stage 1: Data Ingestion
------------------------
Loads the Boston Housing dataset from a local CSV file
and saves it as a raw CSV file.

Input:
    src/data/raw/boston.csv

Output:
    data/raw/data.csv
"""

import os
import pandas as pd

COLUMN_NAMES = [
    "CRIM", "ZN", "INDUS", "CHAS", "NOX", "RM",
    "AGE", "DIS", "RAD", "TAX", "PTRATIO",
    "B", "LSTAT", "target"
]


def load_data() -> pd.DataFrame:
    """Load the Boston Housing dataset from a local file."""

    input_path = os.path.join("src", "data", "raw", "boston.csv")

    # Read a whitespace-separated file (Boston dataset)
    df = pd.read_csv(
        input_path,
        sep=r"\s+",
        header=None,
        names=COLUMN_NAMES,
        engine="python"
    )

    print(f"[data_ingestion] Loaded Boston dataset (shape={df.shape})")

    return df


def save_raw_data(df: pd.DataFrame, out_dir: str = "data/raw") -> None:
    """Save the raw dataset."""
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "data.csv")
    df.to_csv(out_path, index=False)

    print(f"[data_ingestion] Saved raw data -> {out_path} (shape={df.shape})")


def main():
    df = load_data()
    save_raw_data(df)


if __name__ == "__main__":
    main()