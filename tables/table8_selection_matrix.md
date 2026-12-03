# Table 8 — Selection Guidance Matrix

Selection guidance linking study conditions to recommended MMIF configurations, prerequisites and risks, and the corresponding manuscript sections (evidence strength differs across settings; see Section 6.4).

| Study condition | Recommended configuration | Prerequisites and risks | Discussion sec. |
|---|---|---|---|
| Paired sources, voxel-registered, no task labels | Data-level transform-domain or weight-map rules, or unsupervised/self-supervised feature-level fusion | Registration error propagates into the fused image, and label-free objectives provide no task supervision; report registration accuracy alongside fusion metrics | 3.3, 3.4, 5.1 |
| Paired sources, labeled data, moderate compute | Feature-level fusion with multi-encoder or cross-attention blocks | Requires enough paired cases to avoid overfitting; unstable attention maps and omitted unimodal baselines are the main failure modes on small cohorts | 3.4, 5.2–5.4 |
| Misaligned or non-rigidly deformed source pairs | Joint registration–fusion pipelines or deformable cross-modal alignment before feature integration | Alignment modules trained on synthetic warps may not generalize to large clinical or intraoperative shifts; report target registration error alongside fusion and task endpoints | 4.3, 5.5 |
| One modality missing at test time | Missing-modality-aware training, or decision-level combination of available outputs | Needs an explicit availability prior; performance degrades when the most informative modality is absent | 4.3, 5.2, 5.4 |
| Shared patient or lesion label without voxel correspondence | Non-spatial decision-level fusion of calibrated scores or evidence, outside the voxel-correspondence spatial catalog | Score calibration and comparability must be shown; spatial detail is lost by construction, and cross-scale, unregistered, or 2D–3D view-to-volume spatial fusion remains an open problem in Sec. 7.1 | 3.5, 5.4 |
| Interpretability or regulatory scrutiny | Evidence-theoretic, prototype-based, or attribution-constrained fusion | The evidence or attribution must be clinically verifiable; scalability to many modalities is limited | 4.1 |
| Edge or real-time deployment | Neural architecture search, distillation, or state-space models | The accuracy and compute trade-off must be reported on the target hardware, not only on FLOPs | 4.4 |
