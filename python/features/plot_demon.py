
from pathlib import Path

import numpy as np
import soundfile as sf
import matplotlib.pyplot as plt
from scipy import signal

PROJECT_ROOT = Path(__file__).resolve().parents[2]

AUDIO_FILE = (
    PROJECT_ROOT / "datasets" / "raw" / "ShipsEar" / "samples"
    / "22__19_07_13_adventure_maniobra.wav"
)

OUTPUT_DIR = PROJECT_ROOT / "results" / "figures"


def plot_demon():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    audio, sample_rate = sf.read(AUDIO_FILE)

    # Exploratory band selection: 1–5 kHz
    low_cut = 1000
    high_cut = 5000

    sos = signal.butter(
        4,
        [low_cut, high_cut],
        btype="bandpass",
        fs=sample_rate,
        output="sos"
    )

    filtered_audio = signal.sosfiltfilt(sos, audio)

    # Extract amplitude envelope
    analytic_signal = signal.hilbert(filtered_audio)
    envelope = np.abs(analytic_signal)

    # Remove DC component
    envelope = envelope - np.mean(envelope)

    # Calculate modulation spectrum
    frequencies, modulation_psd = signal.welch(
        envelope,
        fs=sample_rate,
        nperseg=65536,
        scaling="density"
    )

    # Display modulation frequencies up to 50 Hz
    mask = frequencies <= 50

    print("DEMON ANALYSIS")
    print("-" * 45)
    print(f"Sample rate: {sample_rate} Hz")
    print(f"Bandpass range: {low_cut}-{high_cut} Hz")
    print("Filter: 4th-order Butterworth")
    print("Envelope: Hilbert transform")
    print(f"Frequency resolution: {frequencies[1] - frequencies[0]:.3f} Hz")

    # Plot envelope and modulation spectrum
    fig, axes = plt.subplots(2, 1, figsize=(13, 8))

    time = np.arange(len(envelope)) / sample_rate
    display_samples = min(len(envelope), 10 * sample_rate)

    axes[0].plot(
        time[:display_samples],
        envelope[:display_samples],
        linewidth=0.6
    )
    axes[0].set_title("DEMON - Amplitude Envelope (First 10 Seconds)")
    axes[0].set_xlabel("Time (seconds)")
    axes[0].set_ylabel("Amplitude")

    axes[1].plot(
        frequencies[mask],
        10 * np.log10(modulation_psd[mask] + 1e-20)
    )
    axes[1].set_title("DEMON - Envelope Modulation Spectrum")
    axes[1].set_xlabel("Modulation Frequency (Hz)")
    axes[1].set_ylabel("PSD (dB)")
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()

    output_file = OUTPUT_DIR / "shipsEar_demon.png"
    plt.savefig(output_file, dpi=300)
    plt.show()

    print("\nFigure saved:")
    print(output_file)
    print("\nDEMON ANALYSIS COMPLETED")


if __name__ == "__main__":
    plot_demon()
