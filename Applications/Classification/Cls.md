# Fusion for Classification

## Task definition

Classification assigns a label to a case, a slice or a region. In MMIF it usually appears as disease classification (tumour grade, Alzheimer disease stage) or as a downstream check that fused features retain diagnostic information.

## Metrics

Accuracy alone is not sufficient. Report AUC, sensitivity and specificity at the operating point, and state the class balance. For multi-class tasks, report per-class recall and the confusion matrix, alongside single-modality, raw-channel concatenation, and modality-dropout baselines under matching splits.

## Representative studies

| Title | Venue, Year | DOI |
|---|---|---|
| [Ensemble of Deep Convolutional Neural Networks Based Multi-Modality Images for Alzheimer's Disease Diagnosis](https://doi.org/10.1049/iet-ipr.2019.0617) | IET Image Processing, 2020 | [10.1049/iet-ipr.2019.0617](https://doi.org/10.1049/iet-ipr.2019.0617) |
| [Automated Medical Diagnosis System Based on Multi-Modality Image Fusion and Deep Learning](https://doi.org/10.1007/s11277-019-06899-6) | Wireless Personal Communications, 2020 | [10.1007/s11277-019-06899-6](https://doi.org/10.1007/s11277-019-06899-6) |
| [An Effective Multimodal Image Fusion Method Using MRI and PET for Alzheimer's Disease Diagnosis](https://doi.org/10.3389/fdgth.2021.637386) | Frontiers in Digital Health, 2021 | [10.3389/fdgth.2021.637386](https://doi.org/10.3389/fdgth.2021.637386) |
| [Alzheimer's Disease Multiclass Diagnosis via Multimodal Neuroimaging Embedding Feature Selection and Fusion](https://doi.org/10.1016/j.inffus.2020.09.002) | Information Fusion, 2021 | [10.1016/j.inffus.2020.09.002](https://doi.org/10.1016/j.inffus.2020.09.002) |
| [Is a PET All You Need? A Multi-Modal Study for Alzheimer's Disease Using 3D CNNs](https://doi.org/10.1007/978-3-031-16431-6_7) | MICCAI 2022 (LNCS 13434), 2022 | [10.1007/978-3-031-16431-6_7](https://doi.org/10.1007/978-3-031-16431-6_7) |
| [MURF: Mutually Reinforcing Multi-Modal Image Registration and Fusion](https://doi.org/10.1109/tpami.2023.3283682) | IEEE Transactions on Pattern Analysis and Machine Intelligence, 2023 | [10.1109/tpami.2023.3283682](https://doi.org/10.1109/tpami.2023.3283682) |
| [A Coupled-GAN Architecture to Fuse MRI and PET Image Features for Multi-Stage Classification of Alzheimer's Disease](https://doi.org/10.1016/j.inffus.2024.102415) | Information Fusion, 2024 | [10.1016/j.inffus.2024.102415](https://doi.org/10.1016/j.inffus.2024.102415) |
| [Multi Input–Multi Output 3D CNN for Dementia Severity Assessment with Incomplete Multimodal Data](https://doi.org/10.1016/j.artmed.2024.102774) | Artificial Intelligence in Medicine, 2024 | [10.1016/j.artmed.2024.102774](https://doi.org/10.1016/j.artmed.2024.102774) |
| [BSAFusion: A Bidirectional Stepwise Feature Alignment Network for Unaligned Medical Image Fusion](https://doi.org/10.1609/aaai.v39i5.32499) | Proceedings of the AAAI Conference on Artificial Intelligence, 2025 | [10.1609/aaai.v39i5.32499](https://doi.org/10.1609/aaai.v39i5.32499) |
| Fuse4Seg: Image-Level Fusion Based Multi-Modality Medical Image Segmentation | arXiv preprint arXiv:2409.10328,  | NR |
| [One Model for All: Low-Level Task Interaction Is a Key to Task-Agnostic Image Fusion](https://doi.org/10.1109/cvpr52734.2025.02617) | Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, 2025 | [10.1109/cvpr52734.2025.02617](https://doi.org/10.1109/cvpr52734.2025.02617) |
| Brain Tumour Segmentation using Multimodal MRI | BMVC Workshop on Deep Learning-based Information Fusion and Its Applications (DIFA), 2025 | NR |

## What to check in an entry

- Whether the integration point is early, intermediate, or late, and whether single-modality, raw-channel concatenation, and modality-permutation or modality-dropout controls were run on the same backbone and split.
- Whether the split is patient-level; slice-level splits inflate accuracy when adjacent slices overlap.
- Whether the label definition is clinical (pathology, follow-up) or proxy (image-derived).

## Note

Controlled evaluations show that adding modalities does not automatically surpass a dominant single modality such as FDG-PET when training and backbone capacity are fixed. Record the integration point, backbone, pretraining data, and unimodal controls together.
