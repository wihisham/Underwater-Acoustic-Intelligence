
from pathlib import Path

import numpy as np
import pandas as pd
import soundfile as sf
from scipy import signal
from scipy.integrate import trapezoid


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

AUDIO_FILE = (
    PROJECT_ROOT
    / "datasets"
    / "raw"
    / "ShipsEar"
    / "samples"
    / "22__19_07_13_adventure_maniobra.wav"
)

OUTPUT_DIR = PROJECT_ROOT / "results" / "tables"


def analyze_frequency():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Load audio
    audio, sample_rate = sf.read(AUDIO_FILE)

    # Calculate Power Spectral Density
    frequencies, psd = signal.welch(
        audio,
        fs=sample_rate,
        nperseg=8192
    )

    # Find dominant frequency peaks
    peaks, _ = signal.find_peaks(psd)

    strongest_peaks = peaks[
        np.argsort(psd[peaks])[-10:][::-1]
    ]

    print("=" * 60)
    print("UNDERWATER ACOUSTIC FREQUENCY ANALYSIS")
    print("=" * 60)

    print(f"\nSample rate: {sample_rate} Hz")
    print(f"Nyquist frequency: {sample_rate / 2:.2f} Hz")

    print("\nTOP 10 FREQUENCY PEAKS")
    print("-" * 45)

    for index, peak in enumerate(strongest_peaks, start=1):
        print(
            f"{index:2d}. "
            f"Frequency: {frequencies[peak]:10.2f} Hz | "
            f"PSD: {psd[peak]:.8e}"
        )

    # Exploratory frequency bands
    bands = [
        ("0-100 Hz", 0, 100),
        ("100-500 Hz", 100, 500),
        ("500-1000 Hz", 500, 1000),
        ("1-5 kHz", 1000, 5000),
        ("5-10 kHz", 5000, 10000),
        ("10 kHz-Nyquist", 10000, sample_rate / 2)
    ]

    total_power = trapezoid(psd, frequencies)

    results = []

    print("\nFREQUENCY BAND POWER")
    print("-" * 60)

    for band_name, low, high in bands:

        mask = (frequencies >= low) & (frequencies <= high)

        band_power = trapezoid(
            psd[mask],
            frequencies[mask]
        )

        percentage = (
            (band_power / total_power) * 100
            if total_power > 0 else 0
        )

        results.append({
            "frequency_band": band_name,
            "lower_frequency_hz": low,
            "upper_frequency_hz": high,
            "power": band_power,
            "power_percentage": percentage
        })

        print(
            f"{band_name:18s}: "
            f"{percentage:8.3f}%"
        )

    # Save results
    df = pd.DataFrame(results)

    output_file = OUTPUT_DIR / "shipsEar_frequency_analysis.csv"
    df.to_csv(output_file, index=False)

    print("\nAnalysis saved to:")
    print(output_file)

    print("\nFREQUENCY ANALYSIS COMPLETED")


if __name__ == "__main__":
    analyze_frequency()
