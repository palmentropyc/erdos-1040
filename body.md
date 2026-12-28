**Statement.** For a compact set K in the plane let A_n(K) be the smallest area of {|p| < 1} over monic polynomials p of degree n with all zeros in K. Problem 1040 asks whether inf A_n(K) is determined by the capacity (transfinite diameter) of K, and whether it is 0 if the capacity is at least 1. Both questions are answered by others: no (Feng et al.; Ghosh and Ramachandran, arXiv 2604.03036) and yes (Ghosh and Ramachandran for capacity > 1; Tzachristas, arXiv 2609.06050, for capacity 1). Problem 116 is the case of the unit disc. This text treats the speed of the decay for capacity 1.

**Known.** Ghosh and Ramachandran (version 3, section 4) recall A_n ≥ c/log n for the disc, prove A_n([−2,2]) ≤ c/n, and write: "It will be interesting to determine whether A_n(K) can only decay like 1/n or 1/log n, or whether other rates are possible." **The first answer is not ours:** the repository the-omega-institute/trureturing (pull request 15447, October 2026, with a Lean proof) shows that other rates are possible. For K = (closed unit disc) ∪ {4} it proves A_n(K) ≤ 20π·2^(−k) for n = k²+k+1 (k ≥ 2). Its notes state, without a checked proof, two-sided bounds of order √n for −log A_n(K) for this K, with k of order √n as the balance, and leave open which rates occur for connected K and whether every rate between stretched-exponential decay and 1/log n occurs.

J. Nistal (conjectures.nist.al, 5 December 2026, Lean) proves A_n([−2,2]) ≤ C·n^(−8/7) for n = m⁷, m ≥ 61, so a connected set can also decay faster than 1/n along a subsequence, and the exponent in (d) below cannot be below 8/7. For the unit disc, Pommerenke (1961, quoted from arXiv 2503.18270) has the lower bound c/n⁴.

**Result.** Theorem. Let K be compact with capacity 1.

(a) −log A_n(K) = o(n), and this is best possible: for every sequence ε_n → 0 there is such a K with A_n(K) ≤ exp(−ε_n n) for all large n.

(b) If K = E ∪ {a}, E connected of capacity 1 and a in the unbounded component of the complement of E, then −log A_n(K) = (2g(a)+o(1))√n, g the Green function of that component with pole at infinity.

(c) For every α in [1/2,1) there is such a K for which −log A_n(K) has the exact order n^α.

(d) If K is connected, then A_n(K) ≥ π/(62500 n⁶) for all n ≥ 1.

For the closed unit disc with the point 4, (b) gives A_n(K) = 16^(−(1+o(1))√n). So for connected sets the decay is never faster than a power of n, and in general every rate below the exponential one is exceeded by some K.

A remark treats another question of the same paper: are Fekete polynomials area minimisers if K is connected? The answer no is also in that repository (pull request 15439: K = [−20,20], n = 4). We show it for K = [−2t,2t], every t > 1 and all n ≥ 4 with t^n > 3072(n−1)^6.

**Method.** Lower bounds for the area: moving the zeros by independent random vectors bounds the product of all distances between zeros, enlarged by a small t, by the largest such product for a neighbourhood of K. So some zero is the centre of a disc in {|p| < 1}. For connected K the largest product is bounded with Faber polynomials. In (b) and (c) one also compares, at an isolated point a of K, the multiplicity of the zero a with the growth of the other factors.

Upper bounds: zeros at points a_i outside E make |p'| large at the zeros in E. In (b) the zeros in E maximise the product of their distances weighted by |z−a|^k; the maximum principle gives |p'| ≥ exp(k g(a)) at each of them, and k ≈ √n is the best choice. In (a) and (c) K is [−2,2] with a sequence of points that converges to 5, and the speed of convergence determines the rate.

**How to check.** PROOF.md is complete (about seven pages) and uses standard facts of potential theory and of univalent functions. `sh run_all.sh python3` (numpy, mpmath; under a minute) is a numerical sanity check of the constants; the proof does not depend on it.

**What is not ours.** Problem 1040 and its answer, the two questions, and the first answers to them named above; the idea of adding an isolated point (used in both sources) and of giving it multiplicity about √n (pull request 15447). The first half of (a), −log A_n(K) = o(n), follows in one line from Theorem 3.3 of Ghosh and Ramachandran, applied to the closed s-neighbourhoods of K, whose capacity exceeds 1 and tends to 1 as s → 0; new in (a) is that it is best possible. The proof of (d) in this form is due to a referee, another instance of the same model.

**Status.** Proved by hand. Not determined: which rates between 1/log n and exp(−c√n) occur, and the best exponent in (d) (between 8/7 and 6). Written by an AI system (Claude Opus 5.6); no human mathematician has checked it.
