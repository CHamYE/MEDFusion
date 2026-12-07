# Multi-Database Retrieval Audit and Corpus Reconciliation

This directory archives the strictly date-bounded two-database query records, anonymized 238-candidate full-text screening ledger, summary JSON, and study-level reconciliation underlying **Section 1.2** and **Fig. 1** of the survey (`January 1, 1988 to March 17, 2026`).

## Files

| File | Contents | Count |
|---|---|---|
| [`summary.json`](summary.json) | Query definitions, annual deduplicated counts (1988–2026), screening flow counts, and 193-study coverage breakdown | 3,944 unique |
| [`pubmed_query_records.json`](pubmed_query_records.json) | Logged PubMed query output bounded by publication (`PDAT`) and Entrez (`EDAT`) dates through `2026/03/17` | 2,131 records |
| [`openalex_query_records.json`](openalex_query_records.json) | Logged OpenAlex `"medical image fusion"` title-and-abstract output bounded through `2026-03-17` | 2,065 records |
| [`full_text_screening_audit.csv`](full_text_screening_audit.csv) | Anonymized candidate-level full-text eligibility decisions (`included_primary_catalog`, `retained_contextual_citation`, `excluded_completely`) | 238 candidates |
| [`corpus_reconciliation.csv`](corpus_reconciliation.csv) | Exact mapping between the 3,944 logged records and the 193 cataloged studies in Tables 3–5 | 193 studies |

## Identification and Screening Flow

| Stage | Count | Notes |
|---|---:|---|
| Logged database records (`PubMed` 2,131 + `OpenAlex` 2,065) | 4,196 | Deduplicated by normalized DOI and compact title (`-252` duplicates → **3,944** unique) |
| Direct logged matches in the 193-study catalog | 118 | `61.1%` (`28` PubMed, `106` OpenAlex, `16` in both) |
| Three-concept topical queries and citation chasing track | 75 | `38.9%` (`22` omit `"fusion"`, `38` omit `"medical"`, `15` outside exact phrase or index) |
| Unique candidate studies assessed at full-text / extraction level | 238 | `236` collaborative workbook entries minus `8` internal duplicates (`3` cross-author overlaps reconciled; `1` level disagreement resolved) plus `10` additional primary studies |
| Excluded from primary catalog | 45 | `7` retained only as contextual/boundary citations; `38` excluded completely (`1` retracted, `2` inaccessible full text, `6` non-medical/non-human, `4` clinical tabular or omics, `2` single-modality or reconstruction, `23` incomplete/unretained legacy records) |
| Cataloged primary MMIF corpus (Tables 3–5) | 193 | Spanning `211` configuration entries across data, feature, and decision levels |

## Quick Check

Run [`../reproduce_audit_and_fig9.py`](../reproduce_audit_and_fig9.py) from the repository root with standard-library Python (`python reproduce_audit_and_fig9.py`) to verify Track 1 deduplication, the 238-candidate screening ledger, the 193-study reconciliation, and all 13 Fig. 9 metric bars. You can also inspect the tables interactively:

```python
import json, pandas as pd

summary = json.load(open("search_audit/summary.json"))
screen = pd.read_csv("search_audit/full_text_screening_audit.csv")
recon = pd.read_csv("search_audit/corpus_reconciliation.csv")
print("Unique records:", summary["unique"])
print("Full-text assessed:", len(screen), screen["decision"].value_counts().to_dict())
print("Direct matches:", int(recon["direct_match"].sum()), "/", len(recon))
print(recon["reconciliation_category"].value_counts())
```
