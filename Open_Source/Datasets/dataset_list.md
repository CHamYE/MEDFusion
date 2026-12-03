# Public Datasets for MMIF

The ten core radiological datasets listed first below are the ones used most often in the surveyed voxel-aligned corpus, followed by four adjacent non-voxel-grid datasets outside the voxel-correspondence spatial catalog.

| Dataset | Primary objective | Modality composition | Release and scale | Source |
|---|---|---|---|---|
| [AANLIB / Whole Brain Atlas](https://www.med.harvard.edu/AANLIB/) | Brain anatomy and neurological disease examples | CT, MRI, PET, SPECT; combinations vary by case | Case-based atlas | https://www.med.harvard.edu/AANLIB/ |
| [BraTS](https://www.med.upenn.edu/cbica/brats/) | Brain-tumour segmentation with expert annotations | Co-registered T1, T1ce, T2, FLAIR | 2020: 369 training cases, four sequences each | https://www.med.upenn.edu/cbica/brats/ |
| [TCIA](https://www.cancerimagingarchive.net/) | Cancer imaging collections; fusion depends on collection | Collection-dependent; multiparametric MRI, PET/CT | Collection-dependent (e.g., TCGA-GBM, 262 subjects) | https://www.cancerimagingarchive.net/ |
| [ADNI](https://adni.loni.usc.edu/) | Longitudinal imaging and biomarkers for aging and Alzheimer disease | Structural MRI and PET; sequences depend on phase | Phase- and visit-dependent cohort | https://adni.loni.usc.edu/ |
| [Imagefusion.org](http://www.imagefusion.org/) | Legacy image-fusion examples | Study-specific pairs; medical subset provenance unverified | No verified current release | http://www.imagefusion.org/ |
| [OASIS](https://www.oasis-brains.org/) | Cross-sectional and longitudinal imaging of aging | OASIS-1: T1; OASIS-3: T1, T2, FLAIR, PET | Cross-sectional and longitudinal cohorts | https://www.oasis-brains.org/ |
| [IXI](https://brain-development.org/ixi-dataset/) | Healthy-subject brain MRI | T1, T2, PD, MRA, diffusion | About 600 subjects from three London hospitals | https://brain-development.org/ixi-dataset/ |
| [CHAOS](https://chaos.grand-challenge.org/) | Abdominal organ segmentation; CT and MRI cohorts not paired | CT; MRI T1-DUAL and T2-SPIR | 40 CT and 40 MRI patients (separate) | https://chaos.grand-challenge.org/ |
| [SynthRAD 2023](https://synthrad2023.grand-challenge.org/) | Synthetic CT generation for radiotherapy | Task 1: MRI-CT; Task 2: CBCT-CT | 540 pairs per task (360/60/120) | https://synthrad2023.grand-challenge.org/ |
| [HECKTOR 2021](https://hecktor.grand-challenge.org/) | Head-and-neck tumour segmentation and outcome | Registered FDG-PET and CT | 224 training and 101 test cases | https://hecktor.grand-challenge.org/ |

## Adjacent cross-scale and view-to-volume datasets

| Dataset | Primary objective | Modality composition | Release and scale | Source |
|---|---|---|---|---|
| [derm7pt](https://derm.cs.sfu.ca/) | Multimodal skin-lesion classification and 7-point checklist evaluation (cross-scale) | Dermoscopic image, clinical photograph, and patient metadata | 1,011 skin lesions combining paired clinical and dermoscopic images with 7-point clinical criteria | https://derm.cs.sfu.ca/ |
| [MILK10k](https://challenge.isic-archive.com/data/) | Hierarchical diagnosis of pigmented and nonpigmented skin cancers (cross-scale) | Clinical close-up photograph, dermoscopic image, metadata, and skin-tone labels | 5,240 lesions (10,480 paired images; 95.7% histopathologically confirmed) | https://doi.org/10.1016/j.jid.2025.06.1594 |
| [PAD-UFES-20](https://doi.org/10.17632/zr7vgbcyr2.1) | Smartphone skin-lesion triage (single image modality plus tabular metadata) | Smartphone clinical photograph and up to 26 clinical and demographic variables | 1,373 patients, 1,641 lesions, and 2,298 photographs (58.4% biopsy-proven) | https://doi.org/10.1016/j.dib.2020.106221 |
| [SERV-CT](https://doi.org/10.1016/j.media.2021.102302) | Validation of stereo-endoscopic 3D reconstruction against cone-beam CT (2D–3D surface alignment) | Static stereo-endoscopic image pairs and manually registered cone-beam CT reference surfaces | 16 stereo-endoscopic pairs from 2 ex vivo porcine torsos with reference depth, disparity, and occlusion maps | https://doi.org/10.1016/j.media.2021.102302 |

## Pairing status

Only some of these datasets provide true paired acquisitions. BraTS, SynthRAD 2023 and HECKTOR 2021 provide registered pairs; CHAOS provides CT and MRI cohorts that are not paired across modalities; AANLIB provides case-level combinations; and derm7pt, MILK10k, PAD-UFES-20, and SERV-CT represent adjacent cross-scale or 2D–3D view-to-volume settings documented separately in Section 6.2 and Table 10.

## Links and licences

Each dataset is governed by its own data-use agreement. Check the licence before redistributing any image. This repository links to the official portals and does not host imaging data.
