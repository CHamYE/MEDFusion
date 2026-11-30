# Multi-Database Retrieval Audit and Corpus Reconciliation

This directory archives the strictly date-bounded two-database query records, summary counts, and study-level reconciliation underlying **Section 1.3** and **Fig. 1** of the survey (`January 1, 1988 to March 17, 2026`).

## Files

| File | Contents | Count |
|---|---|---|
| [`summary.json`](summary.json) | Query definitions, annual deduplicated counts (1988–2026), and 192-study coverage breakdown | 3,944 unique |
| [`pubmed_query_records.json`](pubmed_query_records.json) | Logged PubMed query output bounded by publication (`PDAT`) and Entrez (`EDAT`) dates through `2026/03/17` | 2,131 records |
| [`openalex_query_records.json`](openalex_query_records.json) | Logged OpenAlex `"medical image fusion"` title-and-abstract output bounded through `2026-03-17` | 2,065 records |
| [`corpus_reconciliation.csv`](corpus_reconciliation.csv) | Exact mapping between the 3,944 logged records and the 192 cataloged studies in Tables 3–5 | 192 studies |

## Deduplication and Reconciliation Summary

- **Combined logged records**: `2,131 + 2,065 = 4,196`
- **Removed duplicates** (normalized DOI and normalized compact title): `252`
- **Unique deduplicated records** plotted in Fig. 1a: `3,944`
- **Direct logged matches in the 192-study catalog**: `117 / 192` (`60.9%`: `27` in PubMed, `105` in OpenAlex with overlap)
- **Topical queries and backward/forward citation chasing**: `75 / 192` (`39.1%`: `22` omit `"fusion"` in title/phrase match, `38` omit `"medical"`, and `15` fall outside exact phrase matching or indexing scope)

## Quick Check

```python
import json, pandas as pd

summary = json.load(open("search_audit/summary.json"))
recon = pd.read_csv("search_audit/corpus_reconciliation.csv")
print("Unique records:", summary["unique"])
print("Direct matches:", int(recon["direct_match"].sum()), "/", len(recon))
print(recon["reconciliation_category"].value_counts())
```
