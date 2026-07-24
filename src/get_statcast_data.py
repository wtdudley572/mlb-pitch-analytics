from pathlib import Path
import pandas as pd
from pybaseball import playerid_lookup, statcast_pitcher

# Define project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Looks up and returns MLB player
def lookup_player(last_name: str, first_name: str) -> pd.DataFrame:
    players = playerid_lookup(last_name, first_name)

    if players.empty:
        raise ValueError(f"No player named {first_name} {last_name} found.")

    return players

# Pulls MLB Advanced Media id number from player
def get_mlbam_id(players: pd.DataFrame) -> int:
    if "key_mlbam" not in players.columns:
        raise KeyError("The player does not have an MLBAM id.")

    return int(players.iloc[0]["key_mlbam"])

# Downloads Statcast pitch data from player over certain date range
def download_pitch_data(player_id: int, start_date: str, end_date: str,) -> pd.DataFrame:
    print("Starting Statcast download...")

    pitches = statcast_pitcher(
        start_dt = start_date,
        end_dt = end_date,
        player_id = player_id,
    )

    print("Download complete.")

    return pitches

# Displays basic info from DataSet
def inspect_dataset(data: pd.DataFrame) -> None:
    print()
    print(f"Dataset shape: {data.shape}")
    print(f"Rows: {data.shape[0]}")
    print(f"Columns: {data.shape[1]}")
    print(data.columns.to_list())

# Save DataFrame as CSV file
def save_raw_data(data: pd.DataFrame, filename: str) -> Path:
    RAW_DATA_DIR.mkdir(parents = True, exist_ok = True)

    output_path = RAW_DATA_DIR / filename
    data.to_csv(output_path, index = False)

    print(f"\nSaved data to: {output_path}")

    return output_path

# Runs player lookup, Statcast download, inspection, and save process
def main() -> None:
    players = lookup_player("Skenes", "Paul")

    print(players.to_string())

    player_id = get_mlbam_id(players)

    pitches = download_pitch_data(
        player_id = player_id,
        start_date = "2025-04-01",
        end_date = "2025-04-07",
    )

    inspect_dataset(pitches)

    save_raw_data(
        data = pitches,
        filename = "paul_skenes_2025_sample.csv"
    )

if __name__ == "__main__":
    main()