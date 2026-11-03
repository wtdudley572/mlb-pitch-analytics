from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

# Loads Statcast data
def load_pitch_data():
    csv_path = RAW_DATA_DIR / "paul_skenes_2025_sample.csv"
    return pd.read_csv(csv_path)

def create_pitch_summary(pitches):
    """Summarizes pitch usage, velocity, and spin rate"""

    summary = (
        pitches.groupby("pitch_type")
        .agg(
        pitch_count = ("pitch_type", "size"),
        avg_velocity = ("release_speed", "mean"),
        avg_spin_rate = ("release_spin_rate", "mean")
        )
    )

    summary["usage_pct"] = (
        summary["pitch_count"] / summary["pitch_count"].sum() * 100
    )

    summary = summary.round(1)

    return summary

def main():
    pitches = load_pitch_data()

    summary = create_pitch_summary(pitches)

    print("\nPitch Summary")
    print("-------------")
    print(summary)

    PROCESSED_DATA_DIR.mkdir(parents = True, exist_ok = True)

    output_path = PROCESSED_DATA_DIR / "paul_skenes_pitch_summary.csv"

    summary.to_csv(output_path)

    print(f"\nSaved summary to: {output_path}")

if __name__ == "__main__":
    main()