# Introducing WESAD, a Multimodal Dataset for Wearable Stress and Affect Detection

**Authors:** Philip Schmidt, Attila Reiss, Robert Duerichen, Claus Marberger, Kristof Van Laerhoven

**Affiliations:**
- Philip Schmidt, Kristof Van Laerhoven: University of Siegen, Germany
- Attila Reiss, Robert Duerichen, Claus Marberger: Robert Bosch GmbH, Renningen, Germany

**Published:** ICMI '18, October 16-20, 2018, Boulder, CO, USA

**DOI:** [10.1145/3242969.3242985](https://doi.org/10.1145/3242969.3242985)

**Dataset:** [https://ubicomp.eti.uni-siegen.de/home/datasets/icmi18/](https://ubicomp.eti.uni-siegen.de/home/datasets/icmi18/)

---

## Abstract

Affect recognition aims to detect a person's affective state based on observables, with the goal to e.g. improve human-computer interaction. Long-term stress is known to have severe implications on wellbeing, which call for continuous and automated stress monitoring systems. However, the affective computing community lacks commonly used standard datasets for wearable stress detection which a) provide multimodal high-quality data, and b) include multiple affective states. Therefore, we introduce WESAD, a new publicly available dataset for wearable stress and affect detection. This multimodal dataset features physiological and motion data, recorded from both a wrist- and a chest-worn device, of 15 subjects during a lab study. The following sensor modalities are included: blood volume pulse, electrocardiogram, electrodermal activity, electromyogram, respiration, body temperature, and three-axis acceleration. Moreover, the dataset bridges the gap between previous lab studies on stress and emotions, by containing three different affective states (neutral, stress, amusement). In addition, self-reports of the subjects, which were obtained using several established questionnaires, are contained in the dataset. Furthermore, a benchmark is created on the dataset, using well-known features and standard machine learning methods. Considering the three-class classification problem (baseline vs. stress vs. amusement), we achieved classification accuracies of up to 80%. In the binary case (stress vs. non-stress), accuracies of up to 93% were reached. Finally, we provide a detailed analysis and comparison of the two device locations (chest vs. wrist) as well as the different sensor modalities.

**Keywords:** Affective computing, Emotion recognition, Stress detection, Multimodal dataset, Sensor fusion, Benchmark, User study

---

## 1. Introduction

Affective computing is an emerging field, inspired by the vision to improve human-computer interaction by building empathic machines. Empathic machines detect the affective state of a human user, adapt their 'behaviour' accordingly, and might even exhibit own emotional traits. From a health care point of view, stress, defined as 'nonspecific response of the body to any demand upon it' [25], is a particularly interesting affective state. This is due to the harmful effects of long-term stress, which can range from headaches and troubled sleeping to an increased risk of cardiovascular diseases [4,16,22]. According to the British Health and Safety Executive (HSE), stress accounted for 37% of all work-related ill health cases in 2015/16 [1]. These severe side effects of stress call for automated detection methods.

In order to build a reliable stress detection system, it is important to understand that stress is primarily a physiological response to a stimulus, triggered by the sympathetic nervous system (SNS). During this response a mixture of hormones like cortisol or adrenaline are released, leading to an increased breathing/heart rate and muscle tension. These physiological changes prepare the organism for a physical reaction ('fight-or-flight'). As shown by Kreibig et al. [13] the physiological responses to certain emotional stimuli are also to some extent specific. A psychological model well suited for capturing affective states is Russel's circumplex model [23]. According to this model, affective states can be mapped into a 2D space, using for example the axes valence and arousal. The valence dimension indicates how negative/positive an affective state is perceived. On the arousal axis, which is known to be impacted by stress [9], the state is rated in terms of excitement.

In recent years, the specificity of the physiological responses to stress and emotional stimuli was utilised to train machine learning models to predict the affective state of a subject. Using deep neural networks, trained on audio and/or visual data, a high performance in emotion classification is achieved [17,29]. However, these models are quite demanding in terms of computational resources and are only partially applicable on embedded devices. Classifying stress from audio samples was also successfully done, e.g., by Lu [14]. However, recording audio and/or video data continuously is in terms of privacy quite intrusive, and concerning technical feasibility difficult. Hence, these modalities are only available in specific occasions. Wearable electronic devices, in contrast, are only minimally intrusive. Devices like smart phones/watches are already popular among users. Contemporary wearables can be used to track steps and monitor other physical activities. To keep up with the current trend to quantify vital functions, a desirable next step is to infer affective states based on multimodal wearable sensor data.

Plarre et al. [20] and Hovsepian et al. [8] trained stress detection systems on peripheral physiological data utilising electrocardiogram (ECG), respiration (RESP) and 3-axis accelerometer (ACC) data, recorded by a chest-worn device. Gjoreski et al. [5] used the data of a wrist-worn device recording blood volume pulse (BVP), electrodermal activity (EDA), skin temperature (TEMP), and ACC to train a stress detection model. In order to detect emotions in response to music, Kim et al. [10] used ECG, RESP, EDA, and electromyogram (EMG) data. Distinguishing stress and emotions is not a trivial task, since both have a strong impact on the autonomous nervous system. However, in current affective computing research, stress and emotion detection from wearables are commonly tackled as two disjoint topics. Our work addresses this shortcoming. This is important since, for a holistic affective user model, assessing both stress and emotions is required.

As outlined above, multimodal setups have been used for stress or emotion detection tasks. However, in contrast to many other research fields, there is a lack of commonly used, standardised benchmarking datasets for stress and affect detection. Hence, it is difficult to compare results obtained by different researchers. Our work intends to address this shortcoming as well.

### Main Contributions

1. **A new multimodal, publicly available dataset** is presented. The data has been recorded using two different devices (one chest-based and one wrist-based), each including high-resolution physiological (BVP, ECG, EDA, EMG, RESP, and TEMP) and motion (ACC) modalities.

2. **The dataset bridges the gap** between previous lab studies on stress and emotions, by containing three different affective states (neutral, stress, amusement). In addition, the dataset features self-reported values on the perceived affective state of the subjects, which were obtained using several established questionnaires. These self-reports can be used to train personalised classifiers.

3. **A benchmark is created** using a large amount of well-known features (extracted from physiological and motion signals) and common machine learning methods (Decision Tree (DT), Random Forest (RF), AdaBoost (AB), Linear Discriminant Analysis (LDA) and k-nearest neighbour (kNN)).

---

## 2. Related Work

In recent years, a number of studies have been conducted with the aim to elicit and detect stress based on physiological parameters. For this purpose, stressors like public speaking, mental arithmetic or physical stressors (e.g. cold pressor) were employed [5,8,20]. However, these approaches focus on detecting and classifying stressful vs. non-stressful states and do not take any other affective states into account. Classical machine learning algorithms like the RF were employed to the stress classification task, achieving a 72% accuracy on a three class (no, low, high stress) problem [5]. Kim et al. [10] used four songs to elicit different target emotions, which were then classified using LDA, achieving a subject-independent correct classification ratio of 70%. However, the topic of combining stress and emotion detection systems has only received little attention.

Zenonos et al. [32] presented a mood recognition system capable of distinguishing eight different moods with a subject-independent accuracy of 62.14%. However, as the system was trained and tested on only four subjects, the generalisation properties are questionable.

Although there is intensive research in the field of affective computing from wearable devices, there is only very little publicly available data:

- **Healey et al. [6]** published a dataset on driver stress featuring ECG (496 Hz), EDA (31 Hz), RESP (31 Hz), and EMG (15.5 Hz) data.
- **Picard et al. [19]** published a dataset containing physiological data recorded from one person, who is subject to eight different emotional stimuli over 20 days.
- **Koelstra et al. [12]** published DEAP, a database for emotion analysis using physiological signals, containing EEG (512 Hz), facial videos and peripheral physiological signals (recorded at 512 Hz, then down-sampled to 256 Hz).

The way humans perceive and react to an affective stimulus is very subject dependent. Hence, personalisation is an important issue. In order to train personalised models, subjective ratings of the different affective stimuli are required. These ratings are commonly generated by self-assessment of the subjects. For instance, manikins can be used to generate personalised valence, arousal, dominance, and liking labels [12]. Other studies employed more complex questionnaires such as the PANAS [18] and STAI [5].

---

## 3. Data Collection

This section provides details on the subjects, employed sensors, sensor placement, the study protocol, and the self-reports. The study was approved by the workers council and the data security officer of the research center.

### 3.1 Participants

Due to the defined study protocol, researchers specifically targeted graduate students at the research facility. Exclusion criteria, stated in the study invitation, were pregnancy, heavy smoking, mental disorders, chronic and cardiovascular diseases. In total, 17 subjects participated in the study. Due to sensor malfunction, the data of two participants had to be discarded. The remaining **15 subjects** had a mean age of **27.5 ± 2.4 years**. Twelve subjects were male and three subjects were female.

### 3.2 Sensor Setup and Placement

For the data collection, both a chest- and a wrist-worn device were used:
- **RespiBAN Professional** (chest-worn)
- **Empatica E4** (wrist-worn)

#### Chest Device (RespiBAN)
The RespiBAN is equipped with sensors to measure ACC and RESP, and can function as a hub for up to four additional modalities. Using the four analog ports, ECG, EDA, EMG, and TEMP were recorded. **All signals were sampled at 700 Hz.**

| Signal | Placement |
|--------|-----------|
| RESP | Respiration inductive plethysmograph sensor around chest |
| ECG | Standard three-point ECG |
| EDA | Rectus abdominis (abdomen has high density of sweat glands) |
| TEMP | Sternum |
| EMG | Upper trapezius muscle on both sides of the spine |

#### Wrist Device (Empatica E4)
All subjects wore the Empatica E4 on their non-dominant hand.

| Signal | Sampling Rate |
|--------|---------------|
| BVP | 64 Hz |
| EDA | 4 Hz |
| TEMP | 4 Hz |
| ACC | 32 Hz |

### 3.3 Study Protocol

The goal of the study was to elicit three different affective states (neutral, stress, amusement) in the participants.

```
Version A:
[Baseline] → [Amusement] → [Meditation I] → [Stress] → [Rest] → [Meditation II]

Version B:
[Baseline] → [Stress] → [Rest] → [Meditation I] → [Amusement] → [Meditation II]
```

#### Preparation
- Participants avoided caffeine and tobacco in the hour before the experiment
- No strenuous exercise on the day of the study
- Participants read and signed a consent form
- Sensors were equipped and tested
- RespiBAN and E4 were synchronised manually via a double tap gesture

#### Baseline Condition (~20 minutes)
Subjects were sitting/standing at a table and neutral reading material (magazines) was provided. The baseline condition aimed at inducing a neutral affective state.

#### Amusement Condition (~6.5 minutes / 392 seconds)
Subjects watched a set of eleven funny video clips. Each clip was followed by a short neutral sequence of five seconds. Eight clips were chosen from the corpus by Samson et al. [24], and three videos were chosen by the authors.

#### Stress Condition - Trier Social Stress Test (TSST) (~10 minutes)
The well-studied TSST [11] consists of:
1. **Public speaking task (5 min):** Subjects delivered a speech on their personal traits in front of a three-person panel, focusing on strengths and weaknesses. They had 3 minutes to prepare but could not use notes.
2. **Mental arithmetic task (5 min):** Subjects counted from 2023 to zero, doing steps of 17. When they made a mistake, they had to start over.

After the TSST, participants were given a ten-minute rest period.

#### Meditation (~7 minutes)
A guided meditation based on controlled breathing exercises, instructed via an audio track. Subjects followed instructions with closed eyes while sitting comfortably.

#### Recovery
Sensors were synchronised via double tap gesture, then removed. Subjects were informed that panel members were just 'normal' researchers.

**Total study duration:** approximately 2 hours.

### 3.4 Obtaining Ground Truth

Five self-reports were collected from each participant:

1. **PANAS (Positive and Negative Affect Schedule):** 20 items (ten positive, ten negative), rated on a five-point Likert scale
2. **Additional items:** Stressed?, Frustrated?, Happy?, Sad? (same scale as PANAS)
3. **STAI (State-Trait Anxiety Inventory):** Six items, scored on a four-point Likert scale
4. **SAM (Self-Assessment Manikins):** Labels in the valence-arousal space
5. **SSSQ (Short Stress State Questionnaire):** Nine items to identify type of stress (worry, engagement, or distress)

---

## 4. Methods

### 4.1 Feature Extraction

Segmentation of sensor signals was done using a sliding window with a window shift of 0.25 seconds.

| Modality | Window Size |
|----------|-------------|
| ACC features | 5 seconds |
| Physiological signals | 60 seconds |
| EMG (statistical/frequency) | 5 seconds |

#### Table 1: List of Extracted Features

| Modality | Feature | Description |
|----------|---------|-------------|
| **ACC** | μ_ACC,i, σ_ACC,i | Mean, STD for each axis (x,y,z) and 3D |
| | ∫∥ACC,i∥ | Absolute integral for each/all axes |
| | f^peak_ACC,j | Peak frequency for each axis |
| **ECG/BVP** | μ_HR, σ_HR | Mean, STD of heart rate |
| | μ_HRV, σ_HRV | Mean, STD of heart rate variability |
| | NN50, pNN50 | # and % of HRV intervals differing >50ms |
| | TINN | Triangular interpolation index |
| | rms_HRV | Root mean square of HRV |
| | f^x_HRV | Energy in ULF, LF, HF, UHF bands |
| | f^LF/HF_HRV | Ratio of LF and HF components |
| | LF_norm, HF_norm | Normalised LF and HF components |
| **EDA** | μ_EDA, σ_EDA | Mean, STD of EDA signal |
| | min_EDA, max_EDA | Min and max values |
| | ∂_EDA, range_EDA | Slope and dynamic range |
| | μ_SCL, σ_SCL, σ_SCR | Mean, STD of SCR/SCL |
| | #_SCR | Number of identified SCR segments |
| | ∫_scr | Area under identified SCRs |
| **EMG** | μ_EMG, σ_EMG | Mean, STD of EMG signal |
| | range_EMG | Dynamic range |
| | f^peak_EMG | Peak frequency |
| | PSD(f_EMG) | Energy in seven frequency bands |
| | #peaks_EMG | Number of peaks |
| | μ^Amp_EMG, σ^Amp_EMG | Mean, STD of peak amplitudes |
| **RESP** | μ_I, σ_I, μ_E, σ_E | Mean, STD of inhalation/exhalation duration |
| | I/E | Inhalation/exhalation ratio |
| | range_RESP, vol_insp | Stretch and volume |
| | rate_RESP | Breath rate |
| **TEMP** | μ_TEMP, σ_TEMP | Mean, STD of temperature |
| | min_TEMP, max_TEMP | Min, max temperature |
| | range_TEMP | Dynamic range |
| | ∂_TEMP | Slope |

#### Frequency Bands for HRV
- **ULF (Ultra Low Frequency):** 0.01-0.04 Hz
- **LF (Low Frequency):** 0.04-0.15 Hz
- **HF (High Frequency):** 0.15-0.4 Hz
- **UHF (Ultra High Frequency):** 0.4-1.0 Hz

### 4.2 Classification Algorithms

Five machine learning algorithms were applied (scikit-learn implementations):
- **Decision Tree (DT)**
- **Random Forest (RF):** 100 base estimators
- **AdaBoost (AB):** Decision tree as base estimator, 100 estimators
- **Linear Discriminant Analysis (LDA)**
- **k-Nearest Neighbour (kNN):** k=9

For decision-tree-based algorithms, information gain was used to measure split quality, with minimum samples to split = 20.

### 4.3 Evaluation Metric

- **Accuracy:** Number of correctly classified instances / total samples
- **F1-score:** Harmonic mean of precision and recall (computed per class, then averaged)
- **Evaluation method:** Leave-One-Subject-Out (LOSO) cross-validation

---

## 5. Results and Discussion

### 5.1 Evaluation of Self-reports

#### Table 2: Questionnaire Results

| Condition | PANAS Positive | PANAS Negative | STAI | DIM Valence | DIM Arousal |
|-----------|----------------|----------------|------|-------------|-------------|
| Baseline | 25.5 ± 6.0 | 12.3 ± 2.0 | 10.8 ± 1.9 | 6.7 ± 0.9 | 2.5 ± 0.9 |
| Stress | 31.3 ± 4.7 | 22.0 ± 6.4 | 18.5 ± 2.0 | 4.5 ± 1.6 | 6.8 ± 1.8 |
| Amusement | 25.8 ± 5.1 | 11.4 ± 2.1 | 9.3 ± 2.0 | 7.5 ± 0.6 | 3.0 ± 1.6 |

**SSSQ scores during TSST:**
- Engagement: 11.7 ± 2.3
- Distress: 6.0 ± 2.9
- Worry: 10.6 ± 2.3

The statistical difference between baseline and stress conditions was confirmed with the Wilcoxon signed-rank test.

### 5.2 Evaluation of Sensor Modalities

**Data statistics:**
- ~36 minutes of data per subject (three affective states)
- 15 subjects, 0.25s sliding window → ~133,000 windows
- Class distribution: 53% baseline, 30% stress, 17% amusement

#### Table 3: Three-Class Classification Results (Baseline vs. Stress vs. Amusement)

| Modality | DT Acc | RF Acc | AB Acc | LDA Acc | kNN Acc |
|----------|--------|--------|--------|---------|---------|
| ACC wrist | 53.71 | 56.40 | 57.20 | 47.73 | 45.54 |
| ACC chest | 51.14 | 53.48 | 56.56 | 48.84 | 40.29 |
| BVP (wrist) | 57.57 | 64.09 | 64.46 | 70.17 | 59.44 |
| EDA wrist | 54.36 | 56.57 | 59.85 | 62.32 | 54.98 |
| TEMP wrist | 47.42 | 48.67 | 49.39 | 58.96 | 44.32 |
| Wrist physio | 63.34 | 76.17 | 73.62 | 68.85 | 58.54 |
| ECG (chest) | 57.81 | 60.36 | 61.71 | 66.29 | 54.76 |
| EDA chest | 48.49 | 45.00 | 54.06 | 67.07 | 40.03 |
| EMG | 41.00 | 48.20 | 48.03 | 53.99 | 42.73 |
| RESP | 65.97 | 70.27 | 71.94 | 72.37 | 60.45 |
| TEMP chest | 47.53 | 48.40 | 47.98 | 55.68 | 43.32 |
| **Chest physio** | 58.62 | 71.37 | **80.34** | 79.35 | 57.31 |
| All physio | 62.57 | 73.33 | 79.86 | 78.19 | 59.61 |

**Best result:** 80.34% (AB classifier, all chest physiological modalities)

#### Table 4: Binary Classification Results (Stress vs. Non-stress)

| Modality | DT Acc | RF Acc | AB Acc | LDA Acc | kNN Acc |
|----------|--------|--------|--------|---------|---------|
| BVP (wrist) | 81.39 | 84.18 | 84.10 | 85.83 | 82.06 |
| Wrist physio | 84.88 | 88.33 | 88.05 | 86.46 | 81.96 |
| ECG (chest) | 80.17 | 82.78 | 83.37 | 85.44 | 79.19 |
| RESP | 83.03 | 86.63 | 86.87 | 88.09 | 75.67 |
| **Chest physio** | 84.18 | 92.01 | 89.76 | **93.12** | 81.05 |
| All physio | 85.16 | 87.91 | 89.77 | 92.51 | 83.16 |

**Best result:** 93.12% (LDA classifier, all chest physiological modalities)

#### Table 5: Confusion Matrix (Best Three-Class Setup)

| True \ Estimated | Baseline | Stress | Amusement |
|------------------|----------|--------|-----------|
| Baseline | 64577 | 1408 | 4444 |
| Stress | 3968 | 34997 | 899 |
| Amusement | 12153 | 2374 | 7773 |

The classifier distinguished well between baseline and stress, but had difficulty with baseline vs. amusement.

#### Table 6: Feature Importance

| Rank | Three-Class Task | Binary Task |
|------|------------------|-------------|
| 1 | σ^RESP,chest_E (0.23) | σ^RESP,chest_E (0.35) |
| 2 | μ^ECG,chest_HR (0.11) | μ^ECG,chest_HR (0.20) |
| 3 | min^wrist_TEMP (0.07) | max^wrist_TEMP (0.09) |
| 4 | μ^chest_ACC,3D (0.06) | range^wrist_EDA (0.07) |
| 5 | range^wrist_EDA (0.05) | #^chest_SCR (0.05) |

### Key Findings

1. **Chest-based modalities outperform wrist-based** (80% vs 76% three-class; 93% vs 88% binary)
2. **Adding wrist data to chest data provides no improvement**
3. **RESP is the strongest single modality** (partially due to speaking during TSST)
4. **TEMP is the weakest modality** for affect classification
5. **Subject-specific accuracies range from 69-98%** (three-class) and 82-100% (binary)

---

## 6. Conclusion

WESAD is a multimodal dataset for wearable stress and affect detection featuring all physiological modalities commonly integrated in commercial and medical devices: blood volume pulse (BVP), electrocardiogram (ECG), electrodermal activity (EDA), electromyogram (EMG), respiration (RESP), body temperature (TEMP), and three-axis acceleration (ACC).

### Summary of Results
- **Three-class problem (baseline vs. stress vs. amusement):** up to 80% accuracy
- **Binary problem (stress vs. non-stress):** up to 93% accuracy

### Limitations
- Limited number of subjects (n=15)
- Lack of age and gender diversity

### Future Work
- Use self-reports to create personalised models
- Add meditation as a fourth class
- The dataset is publicly available at: [https://ubicomp.eti.uni-siegen.de/home/datasets/icmi18/](https://ubicomp.eti.uni-siegen.de/home/datasets/icmi18/)

---

## Acknowledgment

The authors thank Rahel Milla and Esther Bosch for many fruitful discussions, and all study participants for their participation.

---

## References

[1] HSE on work related stress. http://www.hse.gov.uk/statistics/causdis/stress/index.htm (2016).

[2] B. Barker, H. Barker, and A. Wadsworth. 1977. Factor analysis of the items of the state-trait anxiety inventory. *Journal of Clinical Psychology* 33, 2 (1977), 450-455.

[3] J. Choi, B. Ahmed, and R. Gutierrez-Osuna. 2012. Development and evaluation of an ambulatory stress monitor based on wearable sensors. *IEEE Transactions on Information Technology in Biomedicine* 16, 2 (2012).

[4] G. Chrousos and P. Gold. 1992. The concepts of stress and stress system disorders: overview of physical and behavioral homeostasis. *Jama* 267, 9 (1992), 1244-1252.

[5] M. Gjoreski, H. Gjoreski, and M. Gams. 2016. Continuous stress detection using a wrist device: In laboratory and real life. In *UbiComp '16*. 1185-1193.

[6] J. Healey and R. Picard. 2005. Detecting stress during real-world driving tasks using physiological sensors. *IEEE Transactions on Intelligent Transportation Systems* 6, 2 (2005), 156-166.

[7] W. Helton and K. Näswall. 2015. Short stress state questionnaire. *European Journal of Psychological Assessment* (2015).

[8] K. Hovsepian, M. al'Absi, and S. Kumar. 2015. cStress: Towards a gold standard for continuous stress assessment in the mobile environment. In *UbiComp '15*. 493-504.

[9] A. Johnson and E. Anderson. 1990. Stress and arousal. (1990).

[10] J. Kim and E. André. 2008. Emotion recognition based on physiological changes in music listening. *IEEE Transactions on Pattern Analysis and Machine Intelligence* 30, 12 (2008), 2067-2083.

[11] C. Kirschbaum, K. Pirke, and D. Hellhammer. 1993. The Trier Social Stress Test – a tool for investigating psychobiological stress responses in a laboratory setting. *Neuropsychobiology* 28, 1-2 (1993), 76-81.

[12] S. Koelstra, C. Muhl, and I. Patras. 2012. DEAP: A database for emotion analysis using physiological signals. *IEEE Transactions on Affective Computing* 3, 1 (2012), 18-31.

[13] S. Kreibig. 2010. Autonomic nervous system activity in emotion: A review. *Biological Psychology* 84, 3 (2010), 394-421.

[14] H. Lu, D. Frauendorfer, and T. Choudhury. 2012. StressSense: Detecting stress in unconstrained acoustic environments using smartphones. In *UbiComp '12*. 351-360.

[15] M. Malik. 1996. Task force of the European society of cardiology and the north American society of pacing and electrophysiology. Heart rate variability. Standards of measurement, physiological interpretation, and clinical use. *Eur Heart J.* 17 (1996), 354-381.

[16] B. McEwen and E. Stellar. 1993. Stress and the individual: mechanisms leading to disease. *Archives of Internal Medicine* 153, 18 (1993), 2093-2101.

[17] S. Mirsamadi, E. Barsoum, and C. Zhang. 2017. Automatic speech emotion recognition using recurrent neural networks with local attention. In *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*. 2227-2231.

[18] A. Muaremi, B. Arnrich, and G. Tröster. 2013. Towards measuring stress with smartphones and wearable devices during workday and sleep. *BioNanoScience* 3, 2 (2013), 172-183.

[19] R. Picard, E. Vyzas, and J. Healey. 2001. Toward machine emotional intelligence: Analysis of affective physiological state. *IEEE Transactions on Pattern Analysis and Machine Intelligence* 23, 10 (2001), 1175-1191.

[20] K. Plarre, A. Raij, and M. Scott. 2011. Continuous inference of psychological stress from sensory measurements collected in the natural environment. In *10th International Conference on Information Processing in Sensor Networks (IPSN)*. 97-108.

[21] A. Reiss and D. Stricker. 2012. Introducing a new benchmarked dataset for activity monitoring. In *16th International Symposium on Wearable Computers (ISWC)*. 108-109.

[22] R. Rosmond and P. Björntorp. 1998. Endocrine and metabolic aberrations in men with abdominal obesity in relation to anxio-depressive infirmity. *Metabolism* 47, 10 (1998), 1187-1193.

[23] J. Russell. 1979. Affective space is bipolar. *American Psychological Association*.

[24] A. Samson, S. Kreibig, and J. Gross. 2016. Eliciting positive, negative and mixed emotional states: A film library for affective scientists. *Cognition and Emotion* 30, 5 (2016), 827-856.

[25] H. Selye. 1976. Stress without distress. In *Psychopathology of Human Adaptation*. 137-146.

[26] C. Setz, B. Arnrich, J. Schumm, R. La Marca, G. Tröster, and U. Ehlert. 2010. Discriminating stress from cognitive load using a wearable EDA device. *IEEE Transactions on Information Technology in Biomedicine* 14, 2 (2010), 410-417.

[27] F.-T. Sun, C. Kuo, H.-T. Cheng, S. Buthpitiya, P. Collins, and M. Griss. 2012. Activity-aware mental stress detection using physiological sensors. In *Mobile Computing, Applications, and Services*. 211-230.

[28] N. A. Taylor and C. A. Machado-Moreira. 2013. Regional variations in transepidermal water loss, eccrine sweat gland density, sweat secretion rates and electrolyte composition in resting and exercising humans. *Extreme Physiology & Medicine* 2, 4 (2013).

[29] P. Tzirakis, G. Trigeorgis, and S. Zafeiriou. 2017. End-to-end multimodal emotion recognition using deep neural networks. *CoRR* (2017).

[30] D. Watson, L. Clark, and A. Tellegen. 1988. Development and validation of brief measures of positive and negative affect: the PANAS scales. *Journal of Personality and Social Psychology* 54, 6 (1988), 1063.

[31] J. Wijsman, B. Grundlehner, and H. Hermens. 2010. Trapezius muscle EMG as predictor of mental stress. In *Wireless Health 2010 (WH '10)*. 155-163.

[32] A. Zenonos, A. Khan, and M. Sooriyabandara. 2016. HealthyOffice: Mood recognition at work using smartphones and wearable sensors. In *PerCom Workshops*.
