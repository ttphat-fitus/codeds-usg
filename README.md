# USG (URL Scam Guard): Vietnamese URL Phishing Analysis

USG (URL Scam Guard) is a CSC17104 Programming for Data Science project using the public PhishVN URL dataset. It combines dataset exploration, five observational research questions, and a domain-aware phishing classification study. The results describe this dataset and are not a production URL safety service.

## Team and ownership

| Member | Student ID | Responsibilities |
|---|---:|---|
| Tiết Trọng Khiêm | 24127058 | Data card, Q1–Q2 |
| Lê Kiến Quốc | 24127115 | Data quality and preprocessing, Q3–Q4 |
| Trịnh Tấn Phát | 24127485 | Auxiliary data, Q5–Q6 |

Each member should be prepared to explain the full analysis, including work owned by other members.

## Dataset and attribution

The project uses [PhishVN, Mendeley Data version 4](https://data.mendeley.com/datasets/b97hxbxtpd/4), DOI [10.17632/b97hxbxtpd.4](https://doi.org/10.17632/b97hxbxtpd.4), contributed by Thai Nguyen Vu of the University of Transport and Communications — Ho Chi Minh City Campus. The dataset is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribute the dataset author and relevant upstream sources when reusing the data.

| Dataset | Local file | Rows | Observed columns | Observation grain |
|---|---|---:|---:|---|
| Main | `data/raw/vn_compphish.csv` | 53,116 | 28 | One URL per row |
| Auxiliary | `data/raw/abuse_type.csv` | 36,706 | 3 | One URL per row |

The open archive used for the analysis is `PhishVN_v3.1.0_open.zip`; the Mendeley v4 record describes a documentation-only update with unchanged data files. Its manifest was checked before extracting the two CSVs. The observed main file has 28 columns, while the release overview describes 21 lexical features plus labels and split information. The notebooks record the actual header rather than forcing the file to match the shorter description.

The main target is `label` (`1 = phishing`, `0 = benign`). The source also provides `train`, `val`, and `test` partitions and confidence tiers `gold`, `silver`, and `bronze`. All bronze rows in this release are labeled phishing, so results can reflect source and tier composition. The auxiliary value `unknown` is intentional and is retained as a category. The source identifies `is_https` as a collection artifact; analyses treat it as an observed association and do not make a causal claim.

Raw data and archives stay local and are excluded from Git. Download the open archive from the Mendeley record and place only `vn_compphish.csv` and `abuse_type.csv` in `data/raw/`. Do not use the separate results bundle for these notebooks.

## Related work

The dataset article is Vu (2026), [*PhishVN: A time-stamped Vietnamese URL phishing dataset with impersonation-scenario labels and confidence tiers*](https://doi.org/10.1016/j.dib.2026.113195). The author also maintains a [public repository](https://github.com/vuthainguyen1602/phishvn) with dataset documentation, processing code, model baselines, audits, benchmarks, and [notebooks](https://github.com/vuthainguyen1602/phishvn/tree/master/notebooks). The public repository describes Logistic Regression and Random Forest URL baselines with multiple seeds and bootstrap intervals, plus broader random-split, temporal, and cross-dataset benchmark protocols.

Q1–Q5 address course-specific questions about URL structure, HTTPS associations, TLDs, repeated domains, and auxiliary metadata. The public baseline uses Logistic Regression and Random Forest with multiple seeds and bootstrap intervals; the repository also documents broader random, temporal, and cross-dataset benchmark protocols. Q6 is a course-scale comparison of a Dummy baseline, Logistic Regression, and Random Forest on the selected local release. It uses domain-grouped cross-validation within `train`, selects an operating threshold on `val`, and evaluates the locked model on `test`. These protocols are not like-for-like, so the reported scores are not compared directly and the project does not claim to reproduce or improve on the public benchmark.

## Research questions

| ID | Question | Owner |
|---|---|---|
| Q1 | Within comparable URL-length and TLD groups, which URL-structure features differ by label, and are the differences robust? | Tiết Trọng Khiêm |
| Q2 | How is HTTPS associated with phishing labels before and after stratifying by TLD and URL length? | Tiết Trọng Khiêm |
| Q3 | Does TLD add information after URL structure is known, and how robust is that information to grouping choices? | Lê Kiến Quốc |
| Q4 | Do URLs in PSL-validated domain groups show different phishing rates from singleton groups after accounting for TLD? | Lê Kiến Quốc |
| Q5 | How consistent is the auxiliary abuse metadata with main labels under URL and hostname matching rules? | Trịnh Tấn Phát |
| Q6 | Can URL-structure and TLD features classify phishing versus benign URLs at intake on unseen domains? | Trịnh Tấn Phát |

## Course depth criteria

| Question | Criteria | How they are met |
|---|---|---|
| Q1 | D3, D4, D5, D6 | Derive path/query ratios; compare within TLD × length strata; report effect sizes and validated-domain bootstrap intervals; vary length bins, rare-TLD thresholds, minimum cell size, and tier scope. |
| Q2 | D4, D5, D6 | Stratify by TLD × length and diagnose tier/source support; estimate a domain-bootstrap interval; compare alternative stratum definitions and report unsupported tier estimates. |
| Q3 | D3, D4, D5, D6 | Derive TLD categories; compare structure-only and TLD-augmented models on the same PSL-domain GroupKFold train folds; report fold means, standard deviations, paired AP gains, and a no-HTTPS robustness check; learn rare-TLD grouping and encoding within each fold. Full-release rate charts are descriptive only. |
| Q4 | D3, D4, D5, D6 | Derive repeated-domain groups and PSL-validated keys; compare within TLD and confidence tiers; bootstrap by domain and report clustered regression intervals; compare pure-stratum and regularized estimates. |
| Q5 | D1, D3, D4, D6 | Merge the auxiliary table with collision-safe URL keys; derive URL-structure summaries; examine tier composition; compare exact URL, normalized URL, and hostname matching. |

Across Q1–Q5, the project uses D1, D3, D4, D5, and D6. D2 is not used because the main CSV does not provide an event-time field for these research questions.

## Findings

- **Q1 — URL structure:** The analysis retained 33,594 of 53,116 URLs in 34 TLD-by-length strata with both labels. Equal-stratum Cliff’s delta was 0.432 for subdomain count (95% domain-bootstrap CI 0.419–0.446) and 0.356 for special-character ratio (0.328–0.383); URL-weighted estimates were 0.448 and 0.341. Path/query effects were small. Directional results were checked across alternate length bins, rare-TLD thresholds, minimum group sizes, and the gold/silver subset.
- **Q2 — HTTPS:** The phishing share was 9.10% for HTTPS and 71.72% for non-HTTPS URLs. The odds ratio changed from 0.039 crude, to 0.200 in the common-support subset, to 0.274 after TLD-by-length adjustment (95% domain-bootstrap CI 0.155–0.442; 34,370 URLs in 39/160 supported strata). Alternate grouping choices gave 0.249–0.299. No confidence tier had a supported stratum with all four HTTPS-by-label cells, and the main file has no collection-feed field. Treat this as a collection-sensitive association, not a safety effect.
- **Q3 — TLD:** In five-fold PSL-domain GroupKFold on `train` only, the structure-plus-HTTPS baseline reached ROC AUC 0.9378 and AP 0.9729. Adding fold-local TLD categories raised these to 0.9595 and 0.9821; fold-local raw-TLD groups reached 0.9620 and 0.9833. Gains remained when HTTPS was removed: ROC AUC rose from 0.9341 to 0.9597 and AP from 0.9710 to 0.9821 with raw TLDs. Full-release TLD rates are labeled descriptive and did not inform Q6 feature choices.
- **Q4 — Repeated domains:** Repeated PSL groups had a 98.85% domain-weighted phishing rate and an 84.05% URL-weighted rate; singleton groups were 15.75% under either measure. The TLD-standardized domain-weighted difference was 72.85 percentage points. Exactly-two-URL groups contained 16,343 domains and were 99.52% phishing, while the 11+ group was 12.22%, so the pattern was not monotonic. PSL reconciliation found 53,077 exact source-`dom` matches, 37 ambiguous values that are themselves public suffixes, and two URL hosts without an ICANN registrable domain, grouped by full-host fallback; validated domains did not overlap across partitions. The 6,248 URL rows in pure-label TLD strata caused a singular fit or non-convergence; excluding them yielded repeated-domain ORs of 1,396 (TLD only) and 987 (TLD plus structure). The all-strata L2-regularized OR was 1,079 and has no conventional CI.
- **Q5 — Auxiliary metadata:** Exact URL matching covered 232/36,706 auxiliary rows (0.63%); case-preserving normalized keys covered 36,642 (99.83%), with 64 unmatched. Neither table had within-table normalized-key collisions. A further 36,410 distinct cross-table raw URL forms shared a normalized key, consistent with scheme/format variants. The join preserved all 53,116 main rows, and no metadata conflicts were found. `unknown` accounted for 32,605 matched rows (88.98%). These matches are phishing-only and support a construction audit, not independent label validation.
- **Q6 — Classification:** Random Forest led on mean grouped-CV AP (0.9821 ± 0.0016), compared with Logistic Regression (0.9786 ± 0.0021) and the Dummy baseline (0.7019 ± 0.0137); its per-fold AP gains over Logistic Regression were 0.0066, 0.0024, 0.0012, 0.0027, and 0.0045 (mean 0.00348). The validation-selected maximum-F2 threshold was 0.0645 (recall 99.05%, FPR 67.78%); a higher threshold targeting at least 95% recall had validation recall 95.02% and FPR 42.60%, while the default 0.50 threshold had recall 84.29% and FPR 18.39%. At the locked threshold, the final test evaluation achieved AP 0.9771, ROC AUC 0.9707, precision 77.37%, recall 99.35%, and FPR 38.52% (95% domain-bootstrap CI 24.08%–56.06%). The confusion matrix was TN 2,364 / FP 1,481 / FN 33 / TP 5,063. This high-recall operating point creates substantial analyst workload.

The results describe this dataset release, not a representative URL population or production risk. Source construction and confidence tiers, label quality, repeated hosting, differing partition prevalence, and the absence of source-feed metadata limit generalization. Domain bootstrap accounts for within-domain dependence but cannot remove selection bias. The model and threshold were selected on train/validation before the test partition was evaluated; no test result was used to change them. See the notebooks for methods, uncertainty, visualizations, sensitivity analyses, and detailed limitations.

## Environment and run order

The declared environment pins Python 3.11.18 and direct runtime dependencies in `environment.yml` (including pandas 2.2.3, scikit-learn 1.6.1, statsmodels 0.14.4, and tldextract 5.1.2). Domain parsing uses the bundled Public Suffix List snapshot documented in `data/reference/`; notebook runs do not fetch a changing list. All saved notebook outputs were regenerated in a fresh environment created from this file. From the repository root:

```bash
conda env create -f environment.yml
conda activate usg
python -m ipykernel install --sys-prefix --name usg --display-name "Python (USG)"
python -m jupyter lab
```

Run notebooks in this order:

1. `notebooks/01_collection_exploration.ipynb`
2. `notebooks/02_analysis_q1_q2.ipynb`
3. `notebooks/02_analysis_q3_q4.ipynb`
4. `notebooks/02_analysis_q5.ipynb`
5. `notebooks/03_ml_question.ipynb`

Run Jupyter from the repository root. The notebooks load data from `data/raw/`; `src/data_io.py`, `src/url_utils.py`, and `src/domain_utils.py` contain shared helpers.
