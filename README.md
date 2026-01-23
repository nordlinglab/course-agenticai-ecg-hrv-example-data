# WESAD Dataset Documentation

**Group:** 2026-Chen-Lin-Wang
**Authors:** Chen Wei, Lin MeiLing, Wang XiaoMing
**License:** CC-BY-4.0 (this documentation); Original dataset license below

---

## Dataset Overview

**WESAD** (WEarable Stress and Affect Detection) is a multimodal dataset for stress detection research, published at ICMI 2018 by Schmidt et al.

| Field | Description |
|-------|-------------|
| **Source** | WESAD (WEarable Stress and Affect Detection) - public dataset from University of Siegen and Robert Bosch GmbH. Published at ICMI 2018. Download: https://uni-siegen.sciebo.de/s/HGdUkoNlW1Ub0Gx |
| **License** | Non-commercial research only. Citation required: Schmidt et al. (2018) "Introducing WESAD, a Multimodal Dataset for Wearable Stress and Affect Detection" ICMI 2018. DOI: 10.1145/3242969.3242985 |
| **Statistics** | See table below. |
| **Format** | Python pickle files (`.pkl`) containing synchronized sensor data. Each subject folder (`S2/`-`S17/`) contains: `SX.pkl` (main data), `SX_quest.csv` (questionnaires), `respiban.txt` (raw RespiBAN), `SX_E4_Data.zip` (raw Empatica), `S2_readme.txt` (subject info). ECG sampled at 700 Hz, labels at 700 Hz (same length). |
| **Preprocessing** | Raw sensor data synchronized across modalities. Labels aligned to 700 Hz sampling rate. No filtering or normalization applied to raw signals. Subjects S1 and S12 excluded due to sensor malfunction. |
| **Privacy** | No PII included. Subjects identified only by anonymous IDs (S2-S17). Demographics limited to age, height, weight, and gender. No names, faces, or identifying information. |
| **Usage** | `import pickle; data = pickle.load(open('WESAD/S2/S2.pkl', 'rb'), encoding='latin1')`. Access ECG: `data['signal']['chest']['ECG']`. Access labels: `data['label']`. Labels: 0=undefined, 1=baseline, 2=stress, 3=amusement, 4=meditation, 5,6,7=other. Use baseline (1) vs stress (2) for binary classification (in original study also amusement (3) was used as non-stress). |

| Property | Value |
|----------|-------|
| **Subjects** | 15 (S2-S17, excluding S1 and S12 due to sensor malfunction) |
| **Demographics** | Mean age 27.5 ± 2.4 years; 12 male, 3 female |
| **Data Length** | ~44 min labeled data |
| **ECG Sampling Rate** | 700 Hz (RespiBAN chest device) |
| **Stress Protocol** | Trier Social Stress Test (TSST) |
| **Conditions** | Baseline, Stress, Amusement, Meditation, Other |
| **Total Duration** | ~2 hours per subject |

---

## Download

Download manually using wget or curl with auto-resume:

```bash
# Using wget (recommended - supports resume)
wget -c https://uni-siegen.sciebo.de/s/HGdUkoNlW1Ub0Gx/download/WESAD.zip -O WESAD.zip

# Using curl (supports resume with -C -)
curl -C - -L -o WESAD.zip https://uni-siegen.sciebo.de/s/HGdUkoNlW1Ub0Gx/download/WESAD.zip
```

The download is approximately **2.25 GB**. Extract to `data-group/2026-Chen-Lin-Wang-data`, which will create the folder `data-group/2026-Chen-Lin-Wang/WESAD/`.

---

## Citation

> Schmidt, P., Reiss, A., Duerichen, R., Marberger, C., & Van Laerhoven, K. (2018).
> Introducing WESAD, a Multimodal Dataset for Wearable Stress and Affect Detection.
> ICMI 2018, pp. 400-408. DOI: [10.1145/3242969.3242985](https://doi.org/10.1145/3242969.3242985)

---

## Data Structure

```
WESAD/
├── wesad_readme.pdf          # Official documentation
├── S2/
│   ├── S2.pkl                # Synchronized data + labels (use this)
│   ├── S2_quest.csv          # Self-report questionnaires
│   ├── S2_readme.txt         # Subject info
│   ├── S2_respiban.txt       # Raw RespiBAN data
│   └── S2_E4_Data.zip        # Raw Empatica E4 data
├── S3/
│   └── ...
...
└── S17/
```

**Note:** S1 and S12 folders are missing due to sensor malfunction.

### Repository Structure

```
2026-Chen-Lin-Wang-data/
├── README.md                     # This file
├── docs/
│   ├── Schmidt2018_WESAD.pdf     # Original paper
│   └── Schmidt2018_WESAD.md      # Paper converted to Markdown
├── figures/                      # Extracted figures from paper
│   └── Schmidt2018_WESAD_Fig1_RespiBAN_sensor_placement.png
├── scripts/
│   ├── extract_figures.py        # Extract figures from PDF
│   ├── extract_pdfplumber.py     # Extract text with pdfplumber
│   └── extract_pypdf2.py         # Extract text with PyPDF2
└── WESAD/                        # Downloaded dataset (not in git)
    ├── wesad_readme.pdf
    ├── S2/ ... S17/
```

---

## Pickle File Format (SX.pkl)

The synchronized pickle file contains a dictionary with these keys:

```python
{
    'subject': 'SX',                    # Subject ID
    'signal': {
        'chest': {                      # RespiBAN data (700 Hz)
            'ACC': ndarray,             # 3-axis accelerometer
            'ECG': ndarray,             # Electrocardiogram (use this)
            'EDA': ndarray,             # Electrodermal activity
            'EMG': ndarray,             # Electromyography
            'Resp': ndarray,            # Respiration
            'Temp': ndarray,            # Temperature
        },
        'wrist': {                      # Empatica E4 data (various rates)
            'ACC': ndarray,             # 32 Hz
            'BVP': ndarray,             # 64 Hz
            'EDA': ndarray,             # 4 Hz
            'TEMP': ndarray,            # 4 Hz
        }
    },
    'label': ndarray,                   # Labels at 700 Hz (same length as ECG)
}
```

---

## Label Definitions

| Label | Condition | Description | Use |
|-------|-----------|-------------|-----|
| 0 | Undefined/Transient | Transition periods | Exclude |
| 1 | Baseline | Neutral reading, standing/sitting (~20 min) | Class 0 |
| 2 | Stress | TSST: public speaking + mental arithmetic (~10 min) | Class 1 |
| 3 | Amusement | Watching funny video clips (~6.5 min) | Exclude |
| 4 | Meditation | Guided breathing exercise (~7 min) | Exclude |
| 5-7 | Other | Should be ignored | Exclude |

For binary stress classification, we used **Baseline (1) vs Stress (2)** only.

---

## Experiment Protocol

Each subject (~2 hours total) followed one of two orderings:

**Version A:** Baseline → Amusement → Meditation I → Stress → Rest → Meditation II
**Version B:** Baseline → Stress → Rest → Meditation I → Amusement → Meditation II

### Condition Details

| Condition | Duration | Description |
|-----------|----------|-------------|
| **Baseline** | ~20 min | Neutral state: sitting/standing, reading magazines |
| **Stress (TSST)** | ~10 min | Trier Social Stress Test (see below) |
| **Amusement** | ~6.5 min | Watching 11 funny video clips |
| **Meditation** | ~7 min | Guided breathing exercise with eyes closed |

### Trier Social Stress Test (TSST)

The stress condition uses the well-validated TSST protocol:

1. **Preparation** (3 min): Subjects prepare a speech about their personal traits (strengths/weaknesses)
2. **Public Speaking** (5 min): Deliver speech in front of a 3-person panel; no notes allowed
3. **Mental Arithmetic** (5 min): Count backwards from 2023 by 17; restart on errors

The TSST reliably induces acute psychosocial stress, validated by elevated cortisol and self-report measures.

---

## Loading Data

```python
import pickle

def load_wesad_subject(data_dir, subject_id):
    with open(f"{data_dir}/{subject_id}/{subject_id}.pkl", 'rb') as f:
        data = pickle.load(f, encoding='latin1')

    ecg = data['signal']['chest']['ECG'].flatten()  # 700 Hz
    labels = data['label']                           # 700 Hz, same length
    return ecg, labels

ecg, labels = load_wesad_subject('WESAD', 'S2')
print(f"ECG samples: {len(ecg)}, Labels: {len(labels)}")
```

---

## Extracting Condition Segments

```python
import numpy as np

def get_condition_mask(labels, condition):
    """Get boolean mask for a specific condition."""
    return labels == condition

# Get stress segments
stress_mask = get_condition_mask(labels, condition=2)
stress_ecg = ecg[stress_mask]

# Get baseline segments
baseline_mask = get_condition_mask(labels, condition=1)
baseline_ecg = ecg[baseline_mask]
```

Note that in the original study also amusement (3) was used as a non-stress state in their binary classification, but here we only use the baseline.

---

## Train/Test Split

Subject-wise split to prevent data leakage:

| Split | Subjects | Count |
|-------|----------|-------|
| Train | S2, S3, S4, S5, S6, S7, S8, S9, S10 | 9 |
| Test | S11, S13, S14, S15, S16, S17 | 6 |

Note that in the original study leave-one-out cross-validation was used, but it can result in data leakage.

---

## Using This Data

See `../../project-code-group/2026-Chen-Lin-Wang-code/README.md` for the complete analysis pipeline.

**Quick example:**
```bash
cd ../../project-code-group/2026-Chen-Lin-Wang-code
source venv/bin/activate
python scripts/train_classifier.py -d ../../data-group/2026-Chen-Lin-Wang-data/WESAD -o models/classifier.joblib
python scripts/run_analysis.py -i ../../data-group/2026-Chen-Lin-Wang-data/WESAD/S2/S2.pkl -o reports/S2.pdf --no-ai
```

---

## Utility Scripts (scripts/)

Helper scripts for extracting content from the reference paper PDF:

| Script | Purpose | Dependencies |
|--------|---------|--------------|
| `extract_figures.py` | Extract figures using PyMuPDF | `PyMuPDF` |
| `extract_pdfplumber.py` | Extract text using pdfplumber | `pdfplumber` |
| `extract_pypdf2.py` | Extract text using PyPDF2 | `PyPDF2` |

These are optional tools for documentation purposes, not required for the analysis pipeline.

---

## License

WESAD is available for **non-commercial research only**:
- Proper citation of the original paper is required
- Data may not be redistributed
- Contact: philip.schmidt@de.bosch.com, attila.reiss@de.bosch.com

---

## References

1. Schmidt P, Reiss A, Duerichen R, Marberger C, Van Laerhoven K (2018). Introducing WESAD, a Multimodal Dataset for Wearable Stress and Affect Detection. *ICMI '18: Proceedings of the 20th ACM International Conference on Multimodal interaction*. DOI: 10.1145/3242969.3242985
