---
kind: sources
---
# Prior-art check, 15 December 2026 UTC

The newest improvement located before this proof was the harmonic upper bound, arXiv v2 dated 13 November 2026. No retrieved paper gave a stronger bound for unrestricted multiclass \(\ell_1\) calibration in the specified game. Citation indexes can lag deposits. The category and Zenodo searches also looked for papers without indexed citations. [Harmonic version history](https://arxiv.org/abs/2610.07740) · [Author's publication list](https://maxkfish.com/research/)

## Citation and category searches

The OpenAlex cited-by searches used the arXiv DOI for each work and restricted the citing publication date to 1 January 2026 onward. The 2026 counts were 16 for Peng, 17 for Fishelson et al., zero for harmonic weights, six for the original extensive-form swap lower bound and five for the expanded paper. All five result sets fit on one page. Semantic Scholar additionally returned citing records for Peng and the expanded swap paper. It rate-limited three other requests, for which the OpenAlex searches succeeded. [Peng citations](https://api.openalex.org/works?filter=cites:W4415154639,from_publication_date:2026-01-01) · [Swap-to-calibration citations](https://api.openalex.org/works?filter=cites:W4415037672,from_publication_date:2026-01-01) · [Harmonic citations](https://api.openalex.org/works?filter=cites:W7220954393,from_publication_date:2026-01-01) · [Original swap citations](https://api.openalex.org/works?filter=cites:W4399912418,from_publication_date:2026-01-01) · [Expanded swap citations](https://api.openalex.org/works?filter=cites:W7161684525,from_publication_date:2026-01-01)

The arXiv Atom search used submitted dates 1 January through 15 December 2026 for cs.LG, cs.DS, cs.GT and stat.ML. It searched titles for calibration or swap regret, and abstracts for high-dimensional calibration or swap regret lower bound. It returned 807, 8, 19 and 169 records respectively, with overlaps. An additional search across the four categories for abstract phrases including online calibration, sequential calibration, calibrated forecasting and lower bound on swap regret returned 35 records. Exact-title web searches for all the calibration papers and the original swap paper supplemented the API results. The replay below emits the record IDs and titles. [Search program](../artifacts/search_replay.py)

## Zenodo

The Zenodo records API was searched without a date limit. Each text query combined calibration with the quoted term below. Each arXiv ID was also searched as a quoted string on its own. All result pages were retrieved, using page size 25.

| Term | Records |
|---|---:|
| simplex | 83 |
| multiclass | 99 |
| multi-class | 89 |
| high-dimensional | 219 |
| swap regret | 2 |
| 2504.09096 | 0 |
| 2505.21460 | 0 |
| 2610.07740 | 0 |

The closest Zenodo result proves a lower bound for *recalibration* with a constraint on excess Brier loss relative to a supplied forecast. That constraint is absent here. Another multiclass paper studies regret for proper losses, and the swap-agnostic regression paper studies contextual regression with a comparator class. [Multiclass recalibration](https://zenodo.org/records/21881507) · [Multiclass U-calibration](https://zenodo.org/records/21802734) · [Swap-agnostic regression](https://zenodo.org/records/22061086)

## Theorem-level screen

- Peng's version history has a single submission, dated 12 April 2025. Its lower-bound parameter calculation is at the end of Section 4. The swap-to-calibration paper's 11 August 2026 version and the harmonic paper's 13 November 2026 version give the baselines in the proof. [Peng](https://arxiv.org/abs/2504.09096) · [Fishelson et al.](https://arxiv.org/abs/2505.21460) · [Fishelson and Mohri](https://arxiv.org/abs/2610.07740)
- The original Daskalakis et al. lower bound and the expanded Anagnostides et al. Theorem 5.6 give the same powers \(1/14,1/6\). The older normal-form paper is the input to the embedding. A 2026 work on response-based approachability gives a lower bound for linear swap regret on preconditioned sets. Its metric, geometry and horizon dependence do not yield the required exponential-horizon strengthening through the \(\ell_1\) reduction. The combinatorial bandit paper also restricts feedback. [Original Theorem 4.1](https://arxiv.org/pdf/2406.13116v1.pdf#page=5) · [Expanded Theorem 5.6](https://arxiv.org/pdf/2605.17665v2.pdf#page=29) · [Normal-form input](https://arxiv.org/abs/2310.19786) · [Response-based approachability](https://arxiv.org/abs/2602.06264) · [Combinatorial bandits](https://arxiv.org/abs/2602.02087)
- The 2026 multidimensional forecasting paper bounds downstream swap regret given the number of downstream actions. Other citing papers study soft-binned calibration decision loss and multicalibration relative to a class of tests. The instance-adaptive multiclass result addresses multicalibration with group tests and gives guarantees depending on the realized sequence. [Downstream forecasting](https://arxiv.org/abs/2606.29533) · [Soft-binned loss](https://arxiv.org/abs/2605.17749) · [Black-box multicalibration](https://arxiv.org/abs/2604.19592) · [Instance-adaptive multicalibration](https://arxiv.org/abs/2610.15954)
- Two papers on sharper sequential calibration exponents concern binary outcomes. A November matching lower bound concerns smooth binary calibration. [Efficient sequential calibration](https://arxiv.org/abs/2607.12928) · [Explicit sequential exponent](https://arxiv.org/abs/2610.07623) · [Smooth calibration lower bound](https://arxiv.org/abs/2611.16097)

Run the following command from the repository root to repeat the primary-index searches. Results reflect the indexes at the time of rerun.

~~~sh
python3 artifacts/search_replay.py
~~~
