
from pathlib import Path

import numpy as np
import soundfile as sf
import matplotlib.pyplot as plt
from scipy import signal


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

OUTPUT_DIR = PROJECT_ROOT / "results" / "figures"


def plot_audio_basics():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Load audio
    audio, sample_rate = sf.read(AUDIO_FILE)

    print("AUDIO SIGNAL ANALYSIS")
    print("-" * 45)
    print(f"Sample rate: {sample_rate} Hz")
    print(f"Number of samples: {len(audio)}")
    print(f"Duration: {len(audio) / sample_rate:.2f} seconds")
    print(f"Minimum amplitude: {np.min(audio):.6f}")
    print(f"Maximum amplitude: {np.max(audio):.6f}")

    # --------------------------------
    # 1. Waveform (first 10 seconds)
    # --------------------------------

    display_duration = 10

    samples_to_plot = min(
        len(audio),
        int(display_duration * sample_rate)
    )

    time = np.arange(samples_to_plot) / sample_rate

    plt.figure(figsize=(12, 4))
    plt.plot(time, audio[:samples_to_plot], linewidth=0.5)

    plt.title("Underwater Acoustic Signal - Waveform")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Amplitude")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    waveform_path = OUTPUT_DIR / "shipsEar_waveform.png"
    plt.savefig(waveform_path, dpi=300)
    plt.show()

    # --------------------------------
    # 2. Power Spectral Density (PSD)
    # --------------------------------

    frequencies, psd = signal.welch(
        audio,
        fs=sample_rate,
        nperseg=8192
    )

    plt.figure(figsize=(12, 4))

    plt.semilogy(frequencies, psd)

    plt.title("Underwater Acoustic Signal - Power Spectral Density")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Power Spectral Density (amplitude²/Hz)")
    plt.grid(True, alpha=0.3)
    plt.xlim(0, sample_rate / 2)

    plt.tight_layout()

    psd_path = OUTPUT_DIR / "shipsEar_psd.png"
    plt.savefig(psd_path, dpi=300)
    plt.show()

    print("\nFigures saved successfully:")
    print(waveform_path)
    print(psd_path)


if __name__ == "__main__":
    plot_audio_basics()
