---
kind: result
evidence_artifacts: ["artifacts/certificate.json", "artifacts/histories.py", "artifacts/input.json", "artifacts/orbits.py", "artifacts/symbolic.py", "artifacts/verify.py", "artifacts/witness-certificate.json", "artifacts/witness.py"]
rerun_command: ["python3", "artifacts/verify.py"]
rerun_expect: "Both witness properties agree. Both degraded witnesses fail their targeted property."
review_pdf_sources: [{"url": "https://arxiv.org/pdf/2610.07740v2.pdf", "page": 10, "sha256": "202ad40d6bf2d6dad677ee8b59205a01cc693b4f455a9875198ca3bba83ffc11"}, {"url": "https://arxiv.org/pdf/2505.21460v2.pdf", "page": 16, "sha256": "c16dfd44823e051a530d7f45a0dd495c73168bf0f34c8e046d0e26341a436d63"}, {"url": "https://arxiv.org/pdf/2504.09096v1.pdf", "page": 8, "sha256": "fdf13424908ff2a082abc3777a03177113dc97d83ae9ba3a20c2c8c4d9ed7a62"}]
---
# Finite checks of the construction

The proof of the minimax bound is analytic. The checks below exercise the witness, its information constraint, and the calibration score on a small instance. They use exact rational arithmetic.

## What fails when a witness uses the wrong node

Take depth two, branching two and three colors. Reveal every past path in full to the forecaster. Over all \(3^6=729\) color assignments, the first column below is the minimum of \(y_s(A_t)\) over assignments and \(t\le s\). The second is the maximum conditional probability that a given coordinate belongs to \(A_t\), over times, past histories of positive probability and coordinates.

| Witness | Minimum covered mass | Maximum conditional inclusion |
|---|---:|---:|
| Right siblings and current leaf | \(1/2\) | \(1/3\) |
| Drop the current leaf | \(0\) | \(1/3\) |
| Also include the first outcome's depth-one coordinate from round two onward | \(1/2\) | \(1\) |

One program counts inclusions among complete colorings with the same history. A second represents a node by its binary heap index. For each depth and digit, it counts independent unvisited nodes and checks for a revealed node. For coverage, forced shared nodes give the minimum for each pair of paths. At either depth, an unselected node of the later path can be colored differently from all selected nodes in its group. This explains why the symbolic minimum is attained. The color count three makes these exhaustive tests small. The theorem uses \(M=4R\) to make the difference \(1/R-2/M\) positive. [Color enumeration](../artifacts/witness.py) · [Node-index check](../artifacts/symbolic.py) · [Witness certificate](../artifacts/witness-certificate.json)

## Three forecasters on the same oblivious vertex law

Use \(R=B=2,\ M=8,\ d=32\), so the full tree has four rounds. At each round independently select one of the two levels uniformly, conditional on the tree, and output the vertex at that level. The following entries are expected **total** distributional \(\ell_1\) calibration errors on prefixes of the same four-round experiment.

| Published algorithm | \(T=1\) | \(T=2\) | \(T=3\) | \(T=4\) |
|---|---:|---:|---:|---:|
| Fishelson–Mohri, harmonic | \(31/16\) | \(55/16\) | \(1385/256\) | \(971213/135424\) |
| Peng, Algorithm 1 | \(31/16\) | \(121/32\) | \(2811/512\) | \(457/64\) |
| Fishelson–Golowich–Mohri–Schneider, TreeCal | \(31/16\) | \(459/128\) | \(1381/256\) | \(1817/256\) |

Harmonic uses the uniform initialization and the published odd-denominator smoothing and replay rules. TreeCal uses branching two, depth two, planned horizon four and the uniform distribution for all arbitrary first-child forecasts. Its output puts half the mass on each active level. Peng uses tuning accuracy \(1/2\) and the distribution over level forecasts in equation (4). Its shortest block has length \(32^3/(1/2)^6>4\), so all its levels return the uniform distribution on the entire measured prefix, irrespective of integer rounding of its level count. These are prefix measurements. Each exceeds \(T/4\) throughout the four horizons. [Harmonic, p. 10](https://arxiv.org/pdf/2610.07740v2.pdf#page=10) · [Peng, p. 8](https://arxiv.org/pdf/2504.09096v1.pdf#page=8) · [TreeCal, p. 16](https://arxiv.org/pdf/2505.21460v2.pdf#page=16)

The first program enumerates full trees up to permutations of colors within each depth and digit. For each of the two bottom digits, the colors under the two parents agree with probability \(1/8\), independently. The four possibilities exhaust the color orbits, since each top digit has only one node. Each of the 16 level-draw sequences has probability \(1/16\). All three forecasters commute with these coordinate permutations. The program accumulates residual vectors at identical forecast points. [Full-tree program](../artifacts/orbits.py)

The second program builds observable histories, exposing only the selected node. When a node is new, each already observed color in its group has probability \(1/8\) and the remaining probability goes to a new color. It unrolls the forecast rules for four rounds and scores primitive integer representations of each forecast against weighted vertex counts in its bin. For both programs the probability sum is exactly one. [History program](../artifacts/histories.py) · [Input](../artifacts/input.json) · [Score certificate](../artifacts/certificate.json)

## Reproduction

From the repository root, run the following command with Python 3. No installation is required. The runner reads the programs and input, executes both pairs independently, and compares the exact outputs with their certificates. [Runner](../artifacts/verify.py)

~~~sh
python3 artifacts/verify.py
~~~

~~~text
12 exact scores agree across both enumerations and satisfy the finite bound.
Both witness properties agree. Both degraded witnesses fail their targeted property.
~~~
