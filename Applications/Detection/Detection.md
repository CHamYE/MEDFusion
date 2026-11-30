# Fusion for Detection

## Task definition

Detection localizes lesions or abnormalities and assigns a confidence. In MMIF it is used for prostate mp-MRI lesions, lung nodules, cervical lesions, and epileptic lesions on fused PET/CT or PET/MRI.

## Metrics

Report mAP at a stated IoU threshold, sensitivity at fixed false positives per case, and the lesion-size distribution. Small lesions dominate the clinical risk and are usually where fusion helps or hurts most.

## Representative studies

| Title | Venue, Year | DOI |
|---|---|---|
| [Yolo-SG: Salience-Guided Detection of Small Objects in Medical Images](https://doi.org/10.1109/icip46576.2022.9898077) | 2022 IEEE International Conference on Image Processing (ICIP), 2022 | [10.1109/icip46576.2022.9898077](https://doi.org/10.1109/icip46576.2022.9898077) |
| Artificial Intelligence Empowered Coronary Artery Imaging: A Review | Computerized Medical Imaging and Graphics, 2026 | NR |
| [A Corresponding Region Fusion Framework for Multi-Modal Cervical Lesion Detection](https://doi.org/10.1109/tcbb.2022.3178725) | IEEE/ACM Transactions on Computational Biology and Bioinformatics, 2024 | [10.1109/tcbb.2022.3178725](https://doi.org/10.1109/tcbb.2022.3178725) |
| [An Adaptive and Lightweight YOLOv5 Detection Model for Lung Tumor in PET/CT Images](https://doi.org/10.1038/s41598-024-79786-1) | Scientific Reports, 2024 | [10.1038/s41598-024-79786-1](https://doi.org/10.1038/s41598-024-79786-1) |
| [Joint Prostate Cancer Detection and Gleason Score Prediction in mp-MRI via FocalNet](https://doi.org/10.1109/TMI.2019.2901928) | IEEE Transactions on Medical Imaging, 2019 | [10.1109/TMI.2019.2901928](https://doi.org/10.1109/TMI.2019.2901928) |
| [Multimodality Attention-Guided 3-D Detection of Nonsmall Cell Lung Cancer in 18F-FDG PET/CT Images](https://doi.org/10.1109/TRPMS.2021.3072064) | IEEE Transactions on Radiation and Plasma Medical Sciences, 2022 | [10.1109/TRPMS.2021.3072064](https://doi.org/10.1109/TRPMS.2021.3072064) |
| [Multi-Level Fusion of FDG PET and MRI for Automated Epileptic Lesion Detection](https://doi.org/10.1109/EMBC53108.2024.10781849) | IEEE EMBC, 2024 | [10.1109/EMBC53108.2024.10781849](https://doi.org/10.1109/EMBC53108.2024.10781849) |

## What to check in an entry

- Whether detection was performed on the fused image or on modality-specific feature maps.
- Whether the lesion-level reference standard is pathology, follow-up imaging, or prospective radiologist reading.
- Whether sensitivity vs. false positives per scan and single-modality detector baselines are reported.

## Note

Detection papers frequently report only mAP. Without a fixed operating point and unimodal comparator, mAP cannot establish whether multimodal fusion outperforms the strongest single-modality detector.
