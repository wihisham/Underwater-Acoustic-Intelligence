
# Experimental Protocol

## 1. Purpose

This document defines the experimental procedures for evaluating underwater vessel acoustic target recognition using digital signal processing (DSP) and machine learning.

The primary methodological priority is preventing data leakage and ensuring reproducible evaluation.

## 2. Dataset Preparation

### Primary Dataset
ShipsEar underwater acoustic database.

### Secondary Dataset
DeepShip, subject to availability and compatibility.

Before experimentation, the following information must be verified:

- Original recording ID
- Audio file name
- Vessel or background class
- Sampling frequency
- Number of channels
- Recording duration
- Recording conditions
- Available metadata

All labels must originate from verified dataset metadata.

## 3. Recording-Level Data Partitioning

### Core Principle

Dataset partitioning must happen at the original recording level, before audio segmentation.

All segments originating from the same original recording must belong to exactly one partition.

### Provisional Split

| Partition | Target proportion |
|---|---:|
| Training | 70% |
| Validation | 15% |
| Testing | 15% |

These proportions are provisional and may change depending on the number of independent recordings and class distribution.

### Grouping Strategy

- Each original recording receives a unique recording ID.
- All segments retain their parent recording ID.
- Recordings are assigned to training, validation or testing.
- No recording ID can occur in more than one partition.

Where feasible, class distribution will be considered during group-based splitting.

## 4. Audio Segmentation

Segmentation will be performed only after recording-level partitioning.

The following parameters will be investigated:

- Segment duration: to be determined experimentally.
- Segment overlap: to be determined experimentally.
- Sampling frequency: verified from source recordings.
- Channel configuration: standardized where necessary.

Each generated segment must retain:

- Segment ID
- Original recording ID
- Class label
- Start time
- End time
- Dataset partition

Segmentation parameters will be fixed before final model evaluation.

## 5. Preprocessing

Potential preprocessing operations include:

1. Audio loading and validation.
2. Channel handling.
3. Sampling-rate standardization, if required.
4. Signal filtering, where justified.
5. Amplitude normalization.
6. Segment generation.

Any preprocessing parameter learned from data must be estimated using training data only.

The same fitted transformation must then be applied to validation and test data.

## 6. DSP Feature Extraction

The study will investigate the following representations:

### Time-Frequency Representations
- Short-Time Fourier Transform (STFT)
- Mel spectrogram

### Narrowband Representation
- LOFAR-style spectrogram

### Modulation Representation
- DEMON spectrum

### Statistical Features
- Mel-Frequency Cepstral Coefficients (MFCC)
- Spectral centroid
- Spectral bandwidth
- Spectral roll-off
- Zero-crossing rate
- Other justified statistical features

Feature extraction parameters will be documented and kept consistent across experiments.

## 7. Model Development

### Classical Machine Learning

- Support Vector Machine (RBF kernel)
- Random Forest

### Deep Learning

- Convolutional Neural Network (CNN)
- ResNet18 or another suitable lightweight architecture

Model selection and hyperparameter tuning will use training and validation data.

The test partition will not be used for model selection.

## 8. Data Leakage Prevention

The following rules are mandatory:

1. Split original recordings before segmentation.
2. Keep all segments from one recording in one partition.
3. Do not fit scalers or normalization statistics on the complete dataset.
4. Do not use test data for feature selection.
5. Do not use test performance to tune hyperparameters.
6. Apply data augmentation only to training data.
7. Preserve recording IDs throughout the pipeline.
8. Verify partition independence programmatically.

A recording-level overlap check must be performed before model training.

## 9. Noise Robustness Evaluation

Noise robustness will be investigated using controlled additive noise.

Potential Signal-to-Noise Ratio (SNR) conditions:

- +10 dB
- 0 dB
- -5 dB

The exact noise sources and generation procedure will be documented.

Noise augmentation, if used during training, must not introduce information from validation or test recordings.

Clean and noisy evaluation results will be reported separately.

## 10. Evaluation Metrics

### Segment-Level Metrics

- Accuracy
- Macro-F1
- Per-class precision
- Per-class recall
- Confusion matrix

### Recording-Level Metrics

Segment predictions will be aggregated by original recording using majority voting or another predefined aggregation method.

Recording-level accuracy and macro-F1 will be reported separately from segment-level results.

## 11. Planned Experiments

| Experiment | Objective |
|---|---|
| E1 | DSP representation comparison |
| E2 | Classical ML model comparison |
| E3 | Deep learning model evaluation |
| E4 | Feature ablation |
| E5 | Noise robustness |
| E6 | Recording-level evaluation |
| E7 | Cross-dataset generalization, if feasible |

All experiments will use the same verified recording-level partition wherever a fair comparison requires it.

## 12. Reproducibility

The following information will be recorded:

- Dataset version and source
- Random seed
- Recording-level split assignments
- Audio preprocessing parameters
- Segmentation parameters
- DSP feature parameters
- Model architecture
- Hyperparameters
- Software and library versions
- Evaluation metrics

Experimental configurations and results will be stored separately from raw audio data.

## 13. Quality Control

Before final evaluation:

- Verify that all audio files can be loaded.
- Check for duplicate recordings.
- Verify label consistency.
- Check recording-level partition independence.
- Inspect class distribution in each partition.
- Confirm that no test data influenced training or model selection.

## 14. Current Status

| Component | Status |
|---|---|
| Sample audio inspection | Completed |
| Exploratory DSP analysis | Completed |
| Full dataset access | Requested |
| Metadata verification | Pending |
| Final split configuration | Pending |
| Segmentation configuration | Pending |
| Feature extraction pipeline | Pending |
| Model training | Not started |
| Final evaluation | Pending |

## 15. Final Experimental Principle

The research will prioritize reliable generalization to unseen recordings rather than artificially high performance caused by segment-level data leakage.

All reported results must come from reproducible experiments using verified labels and documented procedures.
