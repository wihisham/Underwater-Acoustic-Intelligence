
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


def plot_stft():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    audio, sample_rate = sf.read(AUDIO_FILE)

    # STFT calculation
    frequencies, times, Zxx = signal.stft(
        audio,
        fs=sample_rate,
        window="hann",
        nperseg=4096,
        noverlap=3072,
        boundary=None
    )

    # Convert magnitude to relative power in dB
    power_db = 10 * np.log10(
        np.abs(Zxx) ** 2 + 1e-20
    )

    print("STFT ANALYSIS")
    print("-" * 45)
    print(f"Sample rate: {sample_rate} Hz")
    print(f"Frequency resolution: {sample_rate / 4096:.2f} Hz")
    print(f"Time frames: {len(times)}")
    print(f"Frequency bins: {len(frequencies)}")

    # Shared color scale
    vmax = np.max(power_db)
    vmin = vmax - 80

    # --------------------------------
    # Full frequency spectrogram
    # --------------------------------

    fig, ax = plt.subplots(figsize=(13, 5))

    image = ax.pcolormesh(
        times,
        frequencies,
        power_db,
        shading="auto",
        cmap="viridis",
        vmin=vmin,
        vmax=vmax
    )

    ax.set_title("ShipsEar - STFT Spectrogram (Full Frequency)")
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Frequency (Hz)")

    fig.colorbar(
        image,
        ax=ax,
        label="Relative Power (dB)"
    )

    plt.tight_layout()

    full_path = OUTPUT_DIR / "shipsEar_stft_full.png"
    plt.savefig(full_path, dpi=300)
    plt.show()

    # --------------------------------
    # Low-frequency spectrogram
    # --------------------------------

    low_mask = frequencies <= 2000

    fig, ax = plt.subplots(figsize=(13, 5))

    image = ax.pcolormesh(
        times,
        frequencies[low_mask],
        power_db[low_mask, :],
        shading="auto",
        cmap="viridis",
        vmin=vmin,
        vmax=vmax
    )

    ax.set_title("ShipsEar - STFT Spectrogram (0-2000 Hz)")
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Frequency (Hz)")

    fig.colorbar(
        image,
        ax=ax,
        label="Relative Power (dB)"
    )

    plt.tight_layout()

    low_path = OUTPUT_DIR / "shipsEar_stft_low_frequency.png"
    plt.savefig(low_path, dpi=300)
    plt.show()

    print("\nSaved figures:")
    print(full_path)
    print(low_path)

    print("\nSTFT ANALYSIS COMPLETED")


if __name__ == "__main__":
    plot_stft()
