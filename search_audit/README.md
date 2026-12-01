# Multi-Database Retrieval Audit and Corpus Reconciliation

This directory archives the strictly date-bounded two-database query records, anonymized full-text screening counts, summary JSON, and study-level reconciliation underlying **Section 1.3** and **Fig. 1** of the survey (`January 1, 1988 to March 17, 2026`).

## Files

| File | Contents | Count |
|---|---|---|
| [`summary.json`](summary.json) | Query definitions, annual deduplicated counts (1988–2026), screening flow counts, and 192-study coverage breakdown | 3,944 unique |
| [`pubmed_query_records.json`](pubmed_query_records.json) | Logged PubMed query output bounded by publication (`PDAT`) and Entrez (`EDAT`) dates through `2026/03/17` | 2,131 records |
| [`openalex_query_records.json`](openalex_query_records.json) | Logged OpenAlex `"medical image fusion"` title-and-abstract output bounded through `2026-03-17` | 2,065 records |
| [`corpus_reconciliation.csv`](corpus_reconciliation.csv) | Exact mapping between the 3,944 logged records and the 192 cataloged studies in Tables 3–5 | 192 studies |

## Identification and Screening Flow

| Stage | Count | Notes |
|---|---:|---|
| Logged database records (`PubMed` 2,131 + `OpenAlex` 2,065) | 4,196 | Deduplicated by normalized DOI and compact title (`-252` duplicates → **3,944** unique) |
| Direct logged matches in the 192-study catalog | 117 | `60.9%` (`27` PubMed, `105` OpenAlex with overlap) |
| Three-concept topical queries and citation chasing track | 75 | `39.1%` (`22` omit `"fusion"`, `38` omit `"medical"`, `15` outside exact phrase or index) |
| Unique candidate studies assessed at full-text / extraction level | 238 | `236` collaborative workbook entries minus `8` internal duplicates (`5` cross-team overlaps reconciled; `1` level disagreement resolved) plus `10` additional primary studies |
| Excluded from primary catalog | 46 | `19` retained only as contextual/boundary citations; `27` excluded completely (`1` retracted, `1` inaccessible full text without verifiable details, `1` review, `2` out-of-scope domain or reconstruction, `22` incomplete or unretained legacy records) |
| Cataloged primary MMIF corpus (Tables 3–5) | 192 | Spanning `211` configuration entries across data, feature, and decision levels |

## Quick Check

```python
import json, pandas as pd

summary = json.load(open("search_audit/summary.json"))
recon = pd.read_csv("search_audit/corpus_reconciliation.csv")
print("Unique records:", summary["unique"])
print("Full-text assessed:", summary["full_text_screening"]["total_full_text_assessed"])
print("Direct matches:", int(recon["direct_match"].sum()), "/", len(recon))
print(recon["reconciliation_category"].value_counts())
```
