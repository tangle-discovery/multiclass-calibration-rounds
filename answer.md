**Proposed proof.** This argument was written and checked by AI agents. No person has reviewed it.

**Matching lower bound.** For every \(0<\varepsilon\le 1/8\), every integer \(d\ge\varepsilon^{-7/3}\), and every integer \(1\le T\le d^{1/(56\varepsilon)}\), an oblivious law on sequences of vertices of \(\Delta_d\) forces every distributional forecaster to incur
\[
\mathbb E[\mathrm{Cal}_T]\ \ge\ 2\varepsilon T.
\]
Thus \(V_T^{\mathrm{obl}}(d)\ge 2\varepsilon T\) and the same lower bound holds for \(V_T(d)\) with arbitrary simplex outcomes. It also holds in expectation for sampled forecasts on vertex outcomes.

Combined with the harmonic forecaster's upper bound against adaptive adversaries, this gives \(\log T^*(d,\varepsilon)=\Theta((\log d)/\varepsilon)\) throughout this range. On the explicit family \(\varepsilon_k=1/k,\ d_k=k^3\), the ratio of the new horizon exponent to \(B_{\rm low}\) is asymptotic to \(3k^{5/6}\log(k)/56\). [Published upper bound, Theorem 1.2 and Lemma 3.3](https://arxiv.org/pdf/2610.07740v2.pdf#page=14)

The adversary traverses a randomly colored tree. Before round \(t\), a set of unseen colors is hard to forecast, yet it contains a coordinate of every outcome from time \(t\) onward. Two times drawn independently from the same forecast bin are in weakly increasing order with probability at least one half. Testing the bin's empirical outcome distribution on the first time's set gives the lower bound in one step across all tree levels. [Proof](proof.md) · [Prior-art search](review/sources.md) · [Exact checks](review/exact-checks.md)

The general statement rests on the argument in `proof.md`.
