---
kind: claim
evidence_artifacts: ["artifacts/certificate.json", "artifacts/histories.py", "artifacts/input.json", "artifacts/orbits.py", "artifacts/symbolic.py", "artifacts/verify.py", "artifacts/witness-certificate.json", "artifacts/witness.py"]
rerun_command: ["python3", "artifacts/verify.py"]
rerun_expect: "Both witness properties agree. Both degraded witnesses fail their targeted property."
review_pdf_sources: [{"url": "https://arxiv.org/pdf/2610.07740v2.pdf", "page": 11, "sha256": "202ad40d6bf2d6dad677ee8b59205a01cc693b4f455a9875198ca3bba83ffc11"}, {"url": "https://arxiv.org/pdf/2610.07740v2.pdf", "page": 14, "sha256": "202ad40d6bf2d6dad677ee8b59205a01cc693b4f455a9875198ca3bba83ffc11"}, {"url": "https://arxiv.org/pdf/2505.21460v2.pdf", "page": 10, "sha256": "c16dfd44823e051a530d7f45a0dd495c73168bf0f34c8e046d0e26341a436d63"}, {"url": "https://arxiv.org/pdf/2505.21460v2.pdf", "page": 22, "sha256": "c16dfd44823e051a530d7f45a0dd495c73168bf0f34c8e046d0e26341a436d63"}, {"url": "https://arxiv.org/pdf/2504.09096v1.pdf", "page": 14, "sha256": "fdf13424908ff2a082abc3777a03177113dc97d83ae9ba3a20c2c8c4d9ed7a62"}, {"url": "https://arxiv.org/pdf/2504.09096v1.pdf", "page": 21, "sha256": "fdf13424908ff2a082abc3777a03177113dc97d83ae9ba3a20c2c8c4d9ed7a62"}, {"url": "https://arxiv.org/pdf/2605.17665v2.pdf", "page": 29, "sha256": "552ca3f0fef193fa5307e11e9fc1d6518eca62dca0a7f0e68bff743885c8cfd9"}]
---
# A matching round lower bound for multiclass calibration

**Theorem.** Suppose \(0<\varepsilon\le1/8\) and \(d\ge\varepsilon^{-7/3}\). For every integer \(1\le T\le d^{1/(56\varepsilon)}\) there is a law on \([d]^T\), chosen before the game, such that every randomized distributional forecaster has \(\mathbb E[\mathrm{Cal}_T]\ge 2\varepsilon T\) on the corresponding vertex outcomes. In particular, the horizon for worst-case adaptive \(\ell_1\) calibration satisfies
\[
 d^{1/(56\varepsilon)}<T^*(d,\varepsilon)\le \lceil d^{C/\varepsilon}\rceil
\]
for an absolute \(C\).

We first construct simplex-valued outcomes, then draw vertices independently conditional on those outcomes. The lower bound uses the protocol in which the forecaster sees past outcomes when it announces \(\mu_t\). The upper bound is the published harmonic forecaster guarantee.

## 1. Testing two times in the same forecast bin

For \(A\subseteq[d]\), write \(p(A)=\sum_{i\in A}p_i\). In a realized sequence of announcements and outcomes, put \(w_{tp}=\mu_t(p)\), \(W_p=\sum_t w_{tp}\), and \(\nu_p=W_p^{-1}\sum_s w_{sp}y_s\). Sum only over bins with \(W_p>0\). Then \(\mathrm{Cal}_T=\sum_p W_p\|\nu_p-p\|_1\).

Suppose the adversary's underlying randomness defines sets \(A_1,\ldots,A_T\) with two properties for some \(a,b\ge0\).

1. For every realization and every \(s\ge t\), \(y_s(A_t)\ge a\).
2. Just before time \(t\)'s outcome, conditional on the forecaster's available history and independent private coins, each coordinate \(i\) has probability at most \(b\) of belonging to \(A_t\).

Then \(\mathbb E[\mathrm{Cal}_T]\ge (a-2b)T\).

To prove this, fix the entire realization. For each \(p,t\), total variation gives \(\|\nu_p-p\|_1\ge 2(\nu_p(A_t)-p(A_t))\). This follows by summing the positive part of \(\nu_p-p\), whose coordinates sum to zero. Multiply by \(w_{tp}\) and sum. Although the set varies with \(t\), the left side in each bin sums to exactly \(W_p\|\nu_p-p\|_1\).

For the empirical-outcome term, property 1 and nonnegativity give
\[
\begin{aligned}
\sum_t w_{tp}\nu_p(A_t)
 &=\frac1{W_p}\sum_{t,s}w_{tp}w_{sp}\,y_s(A_t)\\
 &\ge \frac{a}{W_p}\sum_{t\le s}w_{tp}w_{sp}
 =\frac{a}{2W_p}\left(W_p^2+\sum_t w_{tp}^2\right)
 \ge \frac{aW_p}{2}.
\end{aligned}
\]
This is a pathwise identity and inequality. It allows the later weights, bin membership and \(W_p\) to depend on all previously observed outcomes. The diagonal term is included even for a bin used only once.

For the forecast term, the mean forecast vector \(m_t=\sum_p w_{tp}p\) is known at announcement time. Property 2 gives \(\mathbb E[m_t(A_t)\mid\text{history, coins}]\le b\sum_i m_t(i)=b\). Taking expectations in the total variation inequality and using \(\sum_p W_p=T\) proves the claim. The only conditioning in this estimate is on information available at the announcement.

## 2. A colored tree with a witness for every later leaf

Choose integers \(R\ge1\), \(B\ge2\), \(M\ge1\) with \(RBM\le d\). Use coordinates \((r,j,c)\in[R]\times[B]\times[M]\). Leave any other coordinates available to the forecaster with zero outcome mass. Form the complete ordered \(B\)-ary tree of depth \(R\). Each nonroot node \(u\), identified with its string of child indices, receives an independent uniform color \(C_u\in[M]\). Draw all colors before play.

Visit the first \(T\) leaves in lexicographic order, for any \(1\le T\le B^R\). If the leaf at time \(t\) is \(k=(k_1,\ldots,k_R)\), use the outcome
\[
 y_t=\frac1R\sum_{r=1}^R e_{(r,k_r,C_{k_{\le r}})}.
\]
These are probability vectors. A coordinate records a depth, a child index and a color. It does not have to record the whole prefix. This gives the dimension \(RBM\) even though there are \(B^R\) leaves.

Define
\[
 A_t=\left\{(r,j,C_{(k_{<r},j)}) : 1\le r\le R,\ k_r<j\le B\right\}
 \quad\cup\quad
 \left\{(R,k_R,C_k)\right\}.
\]
The first set uses the roots of all sibling subtrees to the right of the path. The last coordinate uses the current leaf.

**Coverage.** The current outcome puts \(1/R\) on its leaf coordinate. If \(s>t\), let \(r\) be the first index where its leaf differs from \(k\). Its child index there is some \(j>k_r\), and its prefix through depth \(r\) is \((k_{<r},j)\). Thus \(y_s\) puts \(1/R\) on that node's coordinate in \(A_t\). This holds for each pair in every prefix, including a prefix ending partway through a subtree.

**Conditional probability.** Fix \(t\). Earlier leaves visit neither the current leaf nor any of these right sibling subtrees. Their outcomes are functions of colors outside the nodes used to form \(A_t\). The colors in \(A_t\) therefore retain their uniform laws given the past outcomes, the forecaster's independent random tape, and its announcements computed from them. For a fixed \((r,j)\), the set uses at most one color. In particular at depth \(R\) the current leaf has digit \(k_R\), distinct from every selected right sibling. Consequently, each fixed coordinate belongs to \(A_t\) with conditional probability either \(1/M\) or zero. Two different nodes elsewhere in the tree can use the same coordinate value. Such a collision reveals no information about the independently drawn color of an unvisited node.

Section 1 now gives, simultaneously as a statement about each prefix length,
\[
 \boxed{\quad\mathbb E[\mathrm{Cal}_T]\ge
 \left(\frac1R-\frac2M\right)T,\qquad 1\le T\le B^R,\quad RBM\le d.\quad} \tag{1}
\]
The same law on a full tree supplies the adversary for all these prefixes. A forecaster may know \(T\), the traversal, and the law of all colors.

## 3. Vertex outcomes and private randomization

Before round one, in addition to the tree, draw \(X_t\in\{e_1,\ldots,e_d\}\) independently conditional on the tree, with \(\mathbb E[X_t\mid\text{tree}]=y_t\). Output \(X_1,\ldots,X_T\). The resulting law uses no forecaster information.

Fix an arbitrary vertex-outcome forecaster \(F\). First fix its independent random tape. Its finite-support announcement \(F_t(x_{<t})\) can then be computed from a vertex history, replaying its internal state and prior announcements if needed. On a simplex history \(y_{<t}\), define the deterministic announcement
\[
 \bar\mu_t=\mathbb E_{X_{<t}\sim\prod_{s<t} y_s}\big[F_t(X_{<t})\big].
\]
This is a legal finite mixture since there are at most \(d^{t-1}\) vertex histories. For fixed \(y_{1:T}\), independence of \(X_t\) from \(X_{<t}\) under this product law gives, for every forecast point \(p\),
\[
 \sum_t\bar\mu_t(p)(y_t-p)=
 \mathbb E\left[\sum_t F_t(X_{<t})(p)(X_t-p)\ \middle|\ y_{1:T}\right].
\]
Taking norms and summing over the finite union of all possible bins gives \(\mathrm{Cal}_T(\bar\mu,y)\le \mathbb E[\mathrm{Cal}_T(F,X)\mid y_{1:T}]\). Apply (1) to \(\bar\mu\), then average over the tree and the original random tape. The vertex law therefore gives (1) for every \(F\). In the sampled protocol, fixing all coins also fixes each realized forecast as a function of past vertices. Using its point mass as the announcement gives exactly its realized score. Averaging gives the same lower bound in expectation for sampled forecasts with vertex outcomes.

For completeness, the distributional minimax values also agree across the two outcome models and the two adversary models in the question. To see the upper-bound direction with random finite supports, fix any randomized vertex strategy with expected error at most \(v\) on each fixed vertex sequence. Internally simulate it and round its forecast points to a fixed finite \(\ell_1\) grid of mesh at most \(\delta\) (every point moves by at most \(\delta\)). Merging the resulting bins and applying the triangle inequality increases error by at most \(\delta T\). On each supplied outcome history average the rounded announcements over the private coins of this simulation. The grid keeps the average finite, and convexity gives a deterministic strategy with error at most \(v+\delta T\) on each fixed sequence. The product simulation above extends this guarantee to every fixed simplex sequence. A deterministic strategy with such a guarantee also has it on every sequence produced by an adaptive adversary. Infimize over the original strategy and let \(\delta\downarrow0\). The reverse inequalities follow by restricting adversaries to oblivious vertex sequences. The explicit lower-bound construction above already uses a single law for all forecasters.

## 4. Constants and comparison

Set
\[
 R=\left\lfloor\frac1{4\varepsilon}\right\rfloor,\qquad M=4R,\qquad
 B=\left\lfloor\frac d{4R^2}\right\rfloor .
\]
Then \(RBM\le d\), \(R\ge 1/(8\varepsilon)\), and
\[
 \frac{d}{4R^2}\ge 4d\varepsilon^2\ge 4d^{1/7}.
\]
The second inequality uses \(d\ge\varepsilon^{-7/3}\). Flooring a number at least two preserves at least half its value, so \(B\ge2d^{1/7}\ge2\) and \(B^R\ge d^{1/(56\varepsilon)}\). The coefficient in (1) is \(1/(2R)\ge2\varepsilon\). This proves the theorem for every integer horizon specified, with a strict margin over \(\varepsilon T\). In particular \(T^*>\lfloor d^{1/(56\varepsilon)}\rfloor\), which for integer \(T^*\) also gives \(T^*>d^{1/(56\varepsilon)}\).

The three comparison estimates use natural logarithms.

- **(U).** Fishelson and Mohri's Theorem 1.2 gives the sufficient horizon \(\exp(C\gamma/\varepsilon)\). Their Lemma 3.3 gives the simplex conclusion \(d^{C'/\varepsilon}\) via the \(O(\log d)\) estimate. Together with (1) this proves \(\log T^*=\Theta((\log d)/\varepsilon)\) on the whole stated range. [Theorem 1.2, p. 11](https://arxiv.org/pdf/2610.07740v2.pdf#page=11) · [Lemma 3.3, p. 14](https://arxiv.org/pdf/2610.07740v2.pdf#page=14)
- **(L1).** In \(m=\lfloor(d-1)/2\rfloor\) dimensions, the signed-coordinate embedding with a slack coordinate transfers simplex calibration to calibration on the \(\ell_1\) ball. Best responding to the forecast loss gives full swap regret at most the calibration error times the action set's \(\ell_\infty\) diameter, at most two. Thus the oblivious swap lower bound for losses in the \(\ell_1\) unit ball and actions in \([-1,1]^m\), at accuracy a constant times \(\varepsilon\), gives exponent of order \(\min\{d^{1/14},\varepsilon^{-1/6}\}\) in the cited horizon lower bound. The expanded swap paper retains these powers. [Transfer, pp. 10–11](https://arxiv.org/pdf/2505.21460v2.pdf#page=10) · [Embedding, p. 22](https://arxiv.org/pdf/2505.21460v2.pdf#page=22) · [Expanded Theorem 5.6, p. 29](https://arxiv.org/pdf/2605.17665v2.pdf#page=29)
- **(L2).** Peng uses depth parameter \(R\), branching \(d/R^2\), horizon \((d/R^2)^{R-1}\) and error \(R^{-6R}\) at the root. Equating \(6R\log R\) with \(\log(1/\varepsilon)\) gives \(R\) of order \(\log(1/\varepsilon)/\log\log(1/\varepsilon)\). Our node colors and lexicographic ordering build on that construction. The fresh leaf color covers the diagonal, and the ordered-pair bound replaces the induction over levels. Peng additionally reveals the current outcome distribution in his lower-bound experiment. Our construction uses the information specified in the commission. [Peng, construction, p. 14](https://arxiv.org/pdf/2504.09096v1.pdf#page=14) · [Parameter calculation, p. 21](https://arxiv.org/pdf/2504.09096v1.pdf#page=21)

For the explicit family \(d_k=k^3,\ \varepsilon_k=1/k\), \(k\ge8\), (L1)'s term is \(k^{1/6}\) and (L2)'s comparison term is \(3(\log k)^2/\log\log k=o(k^{1/6})\). Our stated horizon has logarithm \(3k\log k/56\). The ratio to \(B_{\rm low}\) tends to infinity, asymptotically as \(3k^{5/6}\log k/56\), and the ratio to \(B_{\rm up}\) is \(1/56\). All parameter comparisons and the theorem itself are analytic. [Independent finite checks](review/exact-checks.md)

The finite audit uses the [input](artifacts/input.json), [tree enumeration](artifacts/orbits.py), [history enumeration](artifacts/histories.py), [score certificate](artifacts/certificate.json), [color audit](artifacts/witness.py), [node audit](artifacts/symbolic.py), [witness certificate](artifacts/witness-certificate.json) and [reproduction runner](artifacts/verify.py).
