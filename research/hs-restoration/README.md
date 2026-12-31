# Lucas B. Project HS Restoration
**Independent, human-directed, AI-assisted biomedical research | December 29–30, 2026**

## Research objective
Investigate the evidence for durable resolution of hidradenitis suppurativa (HS), distinguishing control of active inflammation, prevention of new lesions, objective structural outcomes, preservation of healthy tissue and durability after treatment. This project also serves as a practical case study of how human–AI collaboration can organize, challenge and validate evidence across a complex scientific question.

I direct the research objectives and priorities; AI assists literature retrieval, computational analysis, code generation, documentation and critical review. No clinical trial, institutional affiliation, independently replicated discovery or demonstrated cure is claimed.

## Progress since the original research portfolio
The cumulative working ledger contains numbered phases 1–79, including acquisition checkpoints, exploratory analyses, negative findings, corrections and prospective experiments. Phase 79 is still partial. The phase count is an internal workflow index, not a count of completed experiments or discoveries.

| Research stream | Work documented |
| --- | --- |
| Tissue and single-cell evidence | Within-subject tissue contrasts; cell-state and detection sensitivity; separation of cell composition from within-group expression. |
| Lymphatic and immune function | Literature and functional-model audits separating fluid transport, immune-cell migration, directional transit and clearance. |
| Epithelial integrity and repair | Explant perturbation contrasts; review of epithelial attachment, migration and normal wound transitions; explicit repair-preservation criteria. |
| Molecular and computational analysis | Longitudinal serum-protein analysis, spatial protease transcript comparisons, topology screening and held-out prediction audits. |
| Fibrosis and structural outcomes | Clinical and imaging endpoint audits, recurrence subtypes, conditional identification bounds, checks for overlapping cohorts and missing outcomes. |
| Recent immune-resolution work | Public transcriptomic and source-workbook analysis, antibody and extracellular cargo studies, evaluation of functional evidence versus molecular proxies. |
| Reproducibility and provenance | Versioned archives, source accession records, original-source preservation, code, CSV outputs, sensitivity analyses and checksums. |

## Selected concrete examples

### 1. Public gene-expression data: inspect before interpreting
Using [GSE307069](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307069), the project acquired three count matrices, each with 58,735 unique features and together containing 26 libraries (not 26 established independent donors). Analyses used multiple normalization and pseudocount choices and leave-one-library-out checks. Output CSVs were reproduced byte-for-byte on reruns. A reference-condition mismatch between the third workbook and GEO annotations was explicitly recorded rather than silently resolved. No causal treatment attribution or formal donor-level differential-expression claim was made for the ambiguous contrast.

### 2. Clinical endpoint audit: response is not structural recovery
A published procedural cohort ([PMID 41812911](https://pubmed.ncbi.nlm.nih.gov/41812911/); supporting review DOI 10.1007/s13555-026-02007-2) illustrates why response and structural outcomes must be distinguished. Using the reported/reconstructed margins of 20 clinical/Doppler responses and 10 structural responses among 26 individuals, the overlap can only be bounded, conditional on the same cohort and margins. It could be anywhere from 4 to 10 individuals. The actual overlap was not available. This is an arithmetic identification bound, not a confidence interval, efficacy estimate, or proof of healed tissue. Cohort reuse and inconsistent published summary percentages were recorded.

A standalone, dependency-free worked example reproduces these bounds below:

```python
n, clinical, structural = 26, 20, 10
lo = max(0, clinical + structural - n)
hi = min(clinical, structural)
assert (lo, hi) == (4, 10)
print("Possible joint responders:", lo, "to", hi)
print("Possible clinical-only responders:", clinical-hi, "to", clinical-lo)
```

### 3. Research integrity: functional evidence versus proxies
Public expression and supplemental-source data were examined with explicit missingness, sample-label and independence constraints. A missing gene in a processed expression table was not treated as zero expression. Directional changes in transcript abundance were not equated with functional recovery, preserved viability or clinical benefit. The latest work prioritizes donor-linked functional assays and objectively measured clinical endpoints over additional unvalidated proxy screens.

## Human–AI research workflow
1. Define a bounded, falsifiable question.
2. Locate original sources and identify whether the data actually measure the proposed endpoint.
3. Check prior phases and accession records to avoid duplicate work.
4. Preserve source provenance and acquisition failures.
5. Perform transparent computational analyses, sensitivity checks and reruns.
6. Record alternative explanations, negative findings and unresolved data limitations.
7. Specify the next discriminating experiment without overstating the result.

This provides a concrete environment in which to investigate AI-assisted scientific reasoning, verification, error detection and the difference between producing a plausible explanation and establishing reliable evidence.

## Verified archive checkpoint
| Item | Value |
| --- | --- |
| Latest reviewed snapshot | v0.79 environmental-transfer follow-up, December 30, 2026 |
| Cumulative research ledger | 1,993 lines; approximately 62,236 whitespace-delimited words |
| Phase 79 reports | 27 |
| Archive entries | 140 (28 Markdown, 27 Python, 72 CSV, 6 XLSX, 3 JSON, 2 GZIP, 1 PDF, 1 TXT) |
| ZIP size | 35,685,804 bytes |
| Integrity | ZIP CRC passed; all 139 listed SHA-256 hashes matched |
| SHA-256 | `07b4892baa733ca6b70f68296072ba9906c9af2f58cc0648094f60042169e2f0` |

These are documentation and integrity measures, not measures of scientific success. The accession index includes sources mentioned as well as analyzed sources. The complete archive and historical versions are maintained privately.

## Next research objectives
Obtain appropriate donor-linked functional evidence, distinguish molecular associations from measured function, validate candidate mechanisms against counterexamples and track structural and durable clinical outcomes separately. Any experimental or clinical work involving people would require appropriate ethical and institutional oversight. No self-experimentation or treatment advice is provided.

## Publication status
This is an updated public research portfolio summary, not a peer-reviewed manuscript or a release of the full private research ledger. Unpublished mechanistic proposals, private records, third-party source files and patient-level research data are excluded pending scientific, privacy and licensing review. The archive integrity was independently checked in the current environment; every historical scientific result has not been independently reproduced.
