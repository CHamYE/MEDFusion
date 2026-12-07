# Open Source: Datasets, Tools and Evaluation

## 📌 Overview

This folder mirrors Section 6 of the survey. It separates five kinds of resource that are often conflated: public datasets, preprocessing tools, training frameworks, evaluation and visualization utilities, and deployment tools, alongside the logged retrieval audit in [`search_audit/`](../search_audit/README.md).

| Folder | Content | Manuscript |
|---|---|---|
| [`Datasets/`](Datasets/dataset_list.md) | Ten core radiological datasets plus four adjacent non-voxel-grid datasets | Section 6.2, Table 10 |
| [`Data_Preprocessing/`](Data_Preprocessing/tool_list.md) | Registration, resampling, normalization, ROI handling | Section 6.1 |
| [`Model_design_and_training_frameworks/`](Model_design_and_training_frameworks/mdtf_list.md) | Frameworks for building and training fusion models | Section 6.3 |
| [`Evaluation_and_visualization/`](Evaluation_and_visualization/evalvisual_list.md) | Metrics, statistical testing, figures | Section 6.4 |
| [`Deployment_and_inference/`](Deployment_and_inference/DeployInfer_list.md) | Export, optimization, packaging | Section 6.1 & Table 9 |
| [`../search_audit/`](../search_audit/README.md) | Logged PubMed & OpenAlex query records, 238-candidate screening audit, and 193-study reconciliation | Section 1.2, Fig. 1 |

![Evaluation metric frequency](../assets/fig9.png)

*Figure 9 of the manuscript: which metric families the 193 surveyed studies actually report.*

## 📋 Tables

- [Table 8 — selection guidance matrix](../tables/table8_selection_matrix.md)
- [Table 9 — software components](../tables/table9_tools.md)
- [Table 10 — public datasets](../tables/table10_datasets.md)
- [Table 11 — evaluation system](../tables/table11_evaluation.md)

## 🔁 Reproducibility protocol

Section 6.1 and Table 9 specify the reproducibility records required across a paired-image pipeline: fixed registration and resampling, stated intensity normalization, explicit metric implementation and parameters, and a patient-level split. The repository records the same fields so that a reported score can be traced to a configuration.

A tool is listed because it performs a defined step, not because it has been used in a reproduced pipeline. The survey therefore separates availability from evidence: a link to code is not a reproduction, and a reported metric is not an external validation.

## 🚫 What is not covered

Commercial clinical platforms, regulatory-cleared software, and in-house hospital pipelines are outside the scope. Their performance claims usually cannot be checked against public data.
