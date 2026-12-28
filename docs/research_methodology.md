
# Research Methodology

## Project Title

Underwater Vessel Acoustic Target Recognition Using DSP and Machine Learning

## 1. Research Overview

This project investigates underwater vessel acoustic target recognition using classical digital signal processing (DSP) representations and machine learning techniques.

The study aims to compare different acoustic representations and evaluate their effectiveness under a recording-level, data-leakage-free experimental framework.

## 2. Research Objectives

1. Analyze underwater acoustic recordings using different DSP techniques.
2. Compare STFT, Mel spectrogram, LOFAR-style representations and DEMON.
3. Develop classical machine learning baselines.
4. Investigate deep learning approaches for acoustic classification.
5. Evaluate model robustness under different noise conditions.
6. Prevent data leakage through recording-level dataset partitioning.

## 3. Dataset

### Primary Dataset
ShipsEar underwater acoustic database.

### Secondary Dataset
DeepShip may be considered for additional experiments and cross-dataset evaluation.

### Dataset Status
- ShipsEar sample archive: obtained.
- Full ShipsEar database: access requested.
- Official metadata: pending.
- Class distribution: pending verification.

No class mapping or recording labels will be assumed without checking the official metadata.

## 4. Preliminary Signal Analysis

Exploratory analysis has been performed on one ShipsEar sample recording.

Completed analyses:

1. Waveform visualization.
2. Power Spectral Density (PSD).
3. Frequency peak and band-power analysis.
4. Short-Time Fourier Transform (STFT).
5. LOFAR-style narrowband spectrogram.
6. DEMON envelope modulation spectrum.

These analyses are preliminary and do not establish validated vessel-specific acoustic signatures.

## 5. DSP Representations

The planned representations are:

- STFT spectrogram
- Mel spectrogram
- LOFAR-style narrowband representation
- DEMON modulation spectrum
- MFCC and statistical spectral features

The final parameters will be selected after examining the complete dataset.

## 6. Data Preprocessing

Planned preprocessing:

1. Read and validate audio files.
2. Verify sample rates and channel configurations.
3. Inspect recording duration and signal quality.
4. Apply appropriate filtering and normalization.
5. Divide recordings into fixed-length segments.
6. Maintain recording IDs for every generated segment.

## 7. Data Leakage Prevention

The dataset will be divided at the original recording level before segmentation.

Segments originating from the same recording must not appear across different dataset partitions.

A provisional split target is:

- Training: 70%
- Validation: 15%
- Testing: 15%

The final split strategy will depend on the number of independent recordings and class distribution.

Class balance and recording-level separation will be verified.

## 8. Planned Models

### Classical Machine Learning
- Support Vector Machine (RBF kernel)
- Random Forest

### Deep Learning
- Convolutional Neural Network (CNN)
- ResNet18 or another suitable lightweight architecture, subject to dataset size.

## 9. Evaluation Metrics

Planned evaluation metrics:

- Accuracy
- Macro-F1 score
- Per-class precision and recall
- Confusion matrix
- Recording-level majority-vote performance

Noise robustness will be explored at selected SNR levels, subject to experimental feasibility.

## 10. Planned Experiments

1. Compare DSP representations.
2. Compare classical machine learning models.
3. Evaluate deep learning models.
4. Perform feature ablation.
5. Evaluate noise robustness.
6. Compare segment-level and recording-level performance.
7. Investigate cross-dataset generalization if suitable data are available.

## 11. Current Limitations

- Only a small sample archive is currently available.
- The full dataset and official metadata are pending.
- Exploratory DSP results are based on a single recording.
- No classification model has been trained yet.
- Final experimental parameters have not been established.

## 12. Research Integrity

All experiments will use verified dataset labels and documented preprocessing procedures.

Training, validation and test recordings will remain independent.

Results will be reported from actual experiments without assuming or fabricating performance values.

## 13. Current Project Status

Exploratory DSP analysis: Completed.

Full dataset access: Requested.

Metadata verification: Pending.

Model development: Not started.

Final evaluation: Pending.
