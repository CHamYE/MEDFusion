"""Reproduce search deduplication, screening counts, reconciliation, and Fig. 9 metric bars.

Uses Python standard library only. Run from anywhere via:
    python reproduce_audit_and_fig9.py
"""

from collections import Counter
import csv
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))


def compact_title(s):
    s = re.sub(r"\\[a-zA-Z]+\{([^}]*)\}", r"\1", s or "")
    return re.sub(r"[^a-z0-9]", "", s.lower())


def norm_doi(d):
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", (d or "").strip().lower())


def pub_year(rec):
    for key in ("year", "pub_year", "pubdate", "publication_year"):
        val = rec.get(key)
        if val:
            match = re.search(r"(19\d\d|20\d\d)", str(val))
            if match:
                return int(match.group(1))
    return 0


def main():
    sa_dir = os.path.join(ROOT, "search_audit")
    pm = json.load(open(os.path.join(sa_dir, "pubmed_query_records.json"), encoding="utf-8"))["records"]
    oa = json.load(open(os.path.join(sa_dir, "openalex_query_records.json"), encoding="utf-8"))["records"]
    summary = json.load(open(os.path.join(sa_dir, "summary.json"), encoding="utf-8"))

    seen_dois, seen_titles = set(), set()
    by_year = Counter()
    duplicates = 0
    for rec in pm + oa:
        doi = norm_doi(rec.get("doi", ""))
        title = compact_title(rec.get("title", ""))
        if (doi and doi in seen_dois) or (title and title in seen_titles):
            duplicates += 1
            continue
        if doi:
            seen_dois.add(doi)
        if title:
            seen_titles.add(title)
        by_year[pub_year(rec)] += 1

    unique_records = sum(by_year.values())
    assert len(pm) == 2131 and len(oa) == 2065
    assert duplicates == 252 and unique_records == 3944
    assert summary["unique"] == unique_records

    with open(os.path.join(sa_dir, "full_text_screening_audit.csv"), encoding="utf-8") as f:
        screen_rows = list(csv.DictReader(f))
    decisions = Counter(r["decision"] for r in screen_rows)
    assert len(screen_rows) == 238
    assert decisions == {
        "included_primary_catalog": 193,
        "retained_contextual_citation": 7,
        "excluded_completely": 38,
    }
    assert sum(int(r["cross_author_overlap"]) for r in screen_rows) == 3
    assert sum(int(r["level_disagreement_resolved"]) for r in screen_rows) == 1

    with open(os.path.join(sa_dir, "corpus_reconciliation.csv"), encoding="utf-8") as f:
        recon_rows = list(csv.DictReader(f))
    assert len(recon_rows) == 193
    pm_hits = sum(int(r["in_pubmed_logged"]) for r in recon_rows)
    oa_hits = sum(int(r["in_openalex_logged"]) for r in recon_rows)
    direct_hits = sum(int(r["direct_match"]) for r in recon_rows)
    recon_cats = Counter(r["reconciliation_category"] for r in recon_rows)
    assert pm_hits == 28 and oa_hits == 106 and direct_hits == 118
    assert recon_cats["topical_and_citation_chasing_omits_fusion"] == 22
    assert recon_cats["topical_and_citation_chasing_omits_medical"] == 38
    assert recon_cats["topical_and_citation_chasing_outside_phrase_or_index"] == 15

    with open(os.path.join(ROOT, "studies_metric_coding.csv"), encoding="utf-8-sig") as f:
        coding_rows = list(csv.DictReader(f))
    assert len(coding_rows) == 193

    families = ["MI", "Q_AB/F", "SSIM", "VIF", "EN", "SD", "SF", "PSNR", "SCD", "DSC", "FMI", "Acc", "MSE"]
    metric_counts = {fam: sum(int(r[f"uses_{fam}"]) for r in coding_rows) for fam in families}
    expected_fig9 = {
        "MI": 89, "Q_AB/F": 71, "SSIM": 66, "VIF": 59, "EN": 56, "SD": 51,
        "SF": 41, "PSNR": 40, "SCD": 27, "DSC": 25, "FMI": 19, "Acc": 15, "MSE": 9,
    }
    assert metric_counts == expected_fig9, metric_counts

    years = [int(r["year"]) for r in coding_rows]
    recent_10 = sum(y >= 2016 for y in years)
    assert min(years) == 1993 and max(years) == 2026 and recent_10 == 168

    print(f"Track 1: PubMed={len(pm)}, OpenAlex={len(oa)}, Duplicates={duplicates}, Unique={unique_records}")
    print(f"Screening: Assessed={len(screen_rows)}, Decisions={dict(decisions)}")
    print(f"Reconciliation: Direct={direct_hits}/193 ({direct_hits/193*100:.1f}%), Track2={193-direct_hits}/193 ({(193-direct_hits)/193*100:.1f}%)")
    print(f"Temporal: Earliest={min(years)}, 2016-2026={recent_10}/193 ({recent_10/193*100:.1f}%)")
    print("Fig. 9 counts:", metric_counts)


if __name__ == "__main__":
    main()
