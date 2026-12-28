
from pathlib import Path

import pandas as pd
import soundfile as sf


# Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_DIR = PROJECT_ROOT / "datasets" / "raw" / "ShipsEar"
OUTPUT_DIR = PROJECT_ROOT / "datasets" / "metadata"

OUTPUT_FILE = OUTPUT_DIR / "shipsEar_audio_inventory.csv"


def inspect_audio_dataset():

    print("=" * 60)
    print("SHIPS EAR AUDIO DATASET INSPECTION")
    print("=" * 60)

    # Find all WAV files recursively
    wav_files = sorted(
        DATASET_DIR.rglob("*"),
        key=lambda path: str(path).lower()
    )

    wav_files = [
    file for file in wav_files
    if file.is_file()
    and file.suffix.lower() == ".wav"
    and "__MACOSX" not in file.parts
    and not file.name.startswith("._")
]

    if not wav_files:
        print("\nERROR: No WAV files found!")
        print(f"Please check dataset directory:\n{DATASET_DIR}")
        return

    records = []
    failed_files = []

    for file in wav_files:

        try:
            info = sf.info(str(file))

            records.append({
                "file_name": file.name,
                "relative_path": str(file.relative_to(DATASET_DIR)),
                "sample_rate": info.samplerate,
                "channels": info.channels,
                "frames": info.frames,
                "duration_seconds": round(info.duration, 4),
                "format": info.format,
                "subtype": info.subtype
            })

        except Exception as error:

            failed_files.append({
                "file": str(file),
                "error": str(error)
            })

    if not records:
        print("\nERROR: No audio files could be inspected.")
        return

    # Create DataFrame
    df = pd.DataFrame(records)

    # Create output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Export inventory
    df.to_csv(OUTPUT_FILE, index=False)

    # Display summary
    print(f"\nTotal WAV files found: {len(wav_files)}")
    print(f"Successfully inspected: {len(records)}")
    print(f"Failed files: {len(failed_files)}")

    print("\nSample rate distribution:")
    print(df["sample_rate"].value_counts().sort_index())

    print("\nChannel distribution:")
    print(df["channels"].value_counts().sort_index())

    print("\nDuration statistics:")
    print(df["duration_seconds"].describe())

    print("\nAudio format distribution:")
    print(df["format"].value_counts())

    print("\nFirst 10 recordings:")
    print(df.head(10).to_string(index=False))

    if failed_files:
        print("\nFiles that could not be inspected:")
        for item in failed_files:
            print(item)

    print("\nInventory saved to:")
    print(OUTPUT_FILE)

    print("\nINSPECTION COMPLETED")


if __name__ == "__main__":
    inspect_audio_dataset()
