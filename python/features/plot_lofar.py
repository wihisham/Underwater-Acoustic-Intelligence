
from pathlib import Path

import numpy as np
import soundfile as sf
import matplotlib.pyplot as plt
from scipy import signal


PROJECT_ROOT = Path(__file__).resolve().parents[2]

AUDIO_FILE = (
    PROJECT_ROOT
    / "datasets"
    / "raw"
    / "ShipsEar"
    / "samples"
    / "22__19_07_13_adventure_maniobra.wav"
)

OUTPUT_DIR = PROJECT_ROOT / "results" / "figures"


def plot_lofar():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    audio, sample_rate = sf.read(AUDIO_FILE)

    # Longer window for better frequency resolution
    frequencies, times, power = signal.spectrogram(
        audio,
        fs=sample_rate,
        window="hann",
        nperseg=16384,
        noverlap=12288,
        detrend="constant",
        scaling="density",
        mode="psd"
    )

    # Convert PSD into dB
    power_db = 10 * np.log10(power + 1e-20)

    # Focus on low frequencies
    mask = frequencies <= 2000

    selected_power = power_db[mask, :]
    selected_frequencies = frequencies[mask]

    vmax = np.max(selected_power)
    vmin = vmax - 70

    print("LOFAR-STYLE ANALYSIS")
    print("-" * 45)
    print(f"Sample rate: {sample_rate} Hz")
    print(f"Window size: 16384 samples")
    print(f"Frequency resolution: {sample_rate / 16384:.3f} Hz")
    print(f"Time frames: {len(times)}")
    print(f"Frequency range: 0-{selected_frequencies[-1]:.1f} Hz")

    fig, ax = plt.subplots(figsize=(14, 6))

    image = ax.pcolormesh(
        times,
        selected_frequencies,
        selected_power,
        shading="auto",
        cmap="viridis",
        vmin=vmin,
        vmax=vmax
    )

    ax.set_title("ShipsEar - LOFAR-Style Narrowband Spectrogram")
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Frequency (Hz)")

    fig.colorbar(
        image,
        ax=ax,
        label="PSD (dB re 1 amplitude²/Hz)"
    )

    plt.tight_layout()

    output_file = OUTPUT_DIR / "shipsEar_lofar_style.png"

    plt.savefig(output_file, dpi=300)
    plt.show()

    print("\nFigure saved:")
    print(output_file)
    print("\nLOFAR-STYLE ANALYSIS COMPLETED")


if __name__ == "__main__":
    plot_lofar()
