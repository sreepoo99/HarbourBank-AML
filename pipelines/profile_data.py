
import json
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
SCHEMA_DIR = BASE_DIR / "data" / "schemas"


def profile_csv(file_path: Path) -> dict:
    """Generate schema and data quality statistics."""

    df = pd.read_csv(file_path, low_memory=False)

    profile = {
        "file_name": file_path.name,
        "row_count": len(df),
        "column_count": len(df.columns),
        "columns": df.columns.tolist(),
        "data_types": {
            col: str(dtype)
            for col, dtype in df.dtypes.items()
        },
        "null_counts": {
            col: int(count)
            for col, count in df.isnull().sum().items()
        },
        "duplicate_rows": int(df.duplicated().sum()),
        "unique_counts": {
            col: int(df[col].nunique())
            for col in df.columns
        },
    }

    return profile


def main():
    SCHEMA_DIR.mkdir(parents=True, exist_ok=True)

    csv_files = sorted(RAW_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(
            "No CSV files found in data/raw"
        )

    profiles = []

    for file_path in csv_files:

        print(f"\nProfiling: {file_path.name}")

        profile = profile_csv(file_path)
        profiles.append(profile)

        print(f"Rows: {profile['row_count']}")
        print(f"Columns: {profile['column_count']}")
        print(f"Duplicates: {profile['duplicate_rows']}")

        output_file = (
            SCHEMA_DIR / f"{file_path.stem}_profile.json"
        )

        with output_file.open("w", encoding="utf-8") as f:
            json.dump(profile, f, indent=4)

    summary_file = SCHEMA_DIR / "dataset_inventory.json"

    with summary_file.open("w", encoding="utf-8") as f:
        json.dump(profiles, f, indent=4)

    print("\nData profiling completed successfully!")
    print(f"Total datasets: {len(profiles)}")
    print(f"Reports saved to: {SCHEMA_DIR}")


if __name__ == "__main__":
    main()
