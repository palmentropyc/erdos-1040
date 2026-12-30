# Minimal lemniscate area for compact sets of capacity one: which rates of decay are possible

## 0. Statement and what was known

For a compact set K ⊂ C let P_n(K) be the set of monic polynomials of degree n with all zeros in K, Λ_p = {z : |p(z)| < 1}, m the area, and

    A_n(K) = inf{ m(Λ_p) : p ∈ P_n(K) }.

Erdős Problem 1040 (Erdős, Herzog, Piranian 1958) asks whether inf_n A_n(K) is determined by the capacity (transfinite diameter) cap K, and whether it is 0 when cap K ≥ 1. **These questions are answered by others**: the first negatively (Feng et al.; Ghosh and Ramachandran [GR], Example 2.1), the second positively ([GR] for cap K > 1; Tzachristas [T] for cap K = 1). Problem 116 is the case of the closed unit disc.

This text is about a further question, printed in [GR], section 4, for sets of capacity 1. After c/log n ≤ A_n for the unit disc and A_n([−2,2]) ≤ c/n they write:

> It will be interesting to determine whether A_n(K) can only decay like 1/n or 1/log n, or whether other rates are possible.

**The first answer to this question is not ours.** The repository the-omega-institute/trureturing (pull request 15447, October 2026, with a Lean proof) shows that other rates are possible: for K = (closed unit disc) ∪ {4} it proves A_n(K) ≤ 20π·2^{−k} for n = k²+k+1 (k ≥ 2). Its notes state, without a checked proof, two-sided bounds of order √n for −log A_n(K) for this K, with k ≍ √n as the balance, and leave open which rates occur for connected K and whether every rate between stretched-exponential decay and 1/log n occurs. J. Nistal (conjectures.nist.al, 5 December 2026, Lean) proves A_n([−2,2]) ≤ C·n^{−8/7} for n = m⁷, m ≥ 61. So a connected set can also decay faster than 1/n along a subsequence, and the exponent in (d) cannot be below 8/7. For the unit disc Pommerenke (1961, quoted from arXiv 2503.18270) has the lower bound c/n⁴. Here we determine how fast A_n(K) can decay.

**Theorem.** *Let K be compact with cap K = 1.*

*(a) −log A_n(K) = o(n). This is best possible: for every sequence ε_n → 0 there is a compact K with cap K = 1 and A_n(K) ≤ exp(−ε_n n) for all large n.*

*(b) If K = E ∪ {a}, where E is compact and connected, cap E = 1, and a lies in the unbounded component of C∖E, then*

    −log A_n(K) = (2g(a)+o(1))·√n,

*where g is the Green function of the unbounded component of C∖E with pole at ∞.*

*(c) For every α ∈ [1/2,1) there are a compact K with cap K = 1 and constants 0 < c < C with c·n^α ≤ −log A_n(K) ≤ C·n^α for all large n.*

*(d) If K is connected, then A_n(K) ≥ π/(62500·n⁶) for all n ≥ 1.*

The first half of (a), −log A_n(K) = o(n), follows in one line from Theorem 3.3 of [GR] (section 2). New in (a) is that it is best possible.

So for connected K the decay is never faster than a power of n, while without connectedness every rate slower than exponential can be exceeded. In (b), g(a) = log|a+√(a²−4)| − log 2 (the branch with g > 0) for E = [−2,2], and g(a) = log|a| for the closed unit disc; for K = (closed unit disc) ∪ {4} this gives A_n(K) = 16^{−(1+o(1))√n}. The number 2g(a) takes every positive value.

Section 6 has a remark on the other open question of [GR], whether Fekete polynomials of connected sets are area minimisers. The answer (no, for K = [−20,20], n = 4) is also in the repository named above (pull request 15439). We show that it is no for every segment of capacity > 1 and all large n.

[GR] S. Ghosh, K. Ramachandran, A note on the Erdős minimal area problem, arXiv 2604.03036v3. [T] I. Tzachristas, A solution to the Erdős Problem #1040, arXiv 2609.06050v1. Feng et al. is quoted from [GR] and [T]. NOTES.md lists what was searched; I found no earlier determination of the rates.

*Conventions.* K^s = {z : dist(z,K) ≤ s}. V_n(K) = max Π_{i<j}|z_i−z_j| over z_1,…,z_n ∈ K; V_n(K)^{2/(n(n−1))} decreases to cap K. ν_E is the equilibrium measure of E, U_μ(z) = ∫log|z−w|dμ(w). If cap E = 1, then U_{ν_E} = g_E on the unbounded component of C∖E, where g_E is the Green function with pole at ∞. Countable sets are polar; adding a countable set to E (with compact union) does not change the capacity or the equilibrium measure. C, c are positive constants that may change from line to line; they do not depend on n.

## 1. Lemmas

**Lemma 1.** *Let K be compact, z_1,…,z_n ∈ K, 0 < t ≤ s. Then Σ_{i≠j}log(|z_i−z_j|+t) ≤ 2 log V_n(K^s) + n²t/s.*

Proof. Let u_1,…,u_n be independent and uniform on the unit circle. For x ∈ C, E log|x+su_i| = max(log|x|,log s). So E log|x+su_i−su_j| ≥ log s, and also ≥ E log|x−su_j| ≥ log|x|. The points z_i+su_i are in K^s. Hence Σ_{i≠j}log max(|z_i−z_j|,s) ≤ E Σ_{i≠j}log|z_i+su_i−z_j−su_j| ≤ 2log V_n(K^s). Finally log(|x|+t) ≤ log max(|x|,s)+t/s. ∎

**Lemma 2.** *Let E be compact and connected with more than one point, κ = cap E, and dist(z,E) ≤ s ≤ κ/4. Then exp(g_E(z)) ≤ 1+2√(s/κ) (with g_E = 0 on the complement of the unbounded component).*

Proof. Let ψ(w) = κ(w+b_0+b_1/w+…) map {|w| > 1} conformally onto the unbounded component of the complement of E in the sphere; g_E(ψ(w)) = log|w|. For z_0 ∈ E the function h(ζ) = κ/(ψ(1/ζ)−z_0) = ζ+… is univalent in the unit disc, so |h(ζ)| ≤ |ζ|/(1−|ζ|)², which means

    (1)   |ψ(w)−z_0| ≥ κ(|w|−1)²/|w|.

If |ψ(w)−z_0| ≤ s, then x = |w|−1 satisfies x² ≤ (s/κ)(1+x), and x ≤ 2√(s/κ) because s/κ ≤ 1/4. ∎

**Lemma 3.** *Let E be compact and connected, κ = cap E > 0. Then V_n(E)² ≤ κ^{n(n−1)}(4e²n³)^n.*

Proof. We may suppose κ = 1. Let F_i be the Faber polynomials of E: F_i is monic of degree i and F_i(z) = (2πi)^{-1}∮_{|w|=R}w^iψ'(w)/(ψ(w)−z)dw for z ∈ E, R > 1. With h as above (z_0 = z), wψ'(w)/(ψ(w)−z) = ζh'(ζ)/h(ζ), ζ = 1/w, and the last quotient has modulus ≤ (1+|ζ|)/(1−|ζ|). With R = 1+1/i we get |F_i| ≤ R^i(R+1)/(R−1) ≤ e(2i+1) ≤ 2en on E for 1 ≤ i ≤ n−1, and F_0 = 1. The Vandermonde determinant is det(F_i(z_j)), so by Hadamard's inequality V_n(E) ≤ (√n·2en)^n. ∎

**Lemma 4.** *Let E be compact and connected, cap E = 1, z_1,…,z_m ∈ E, 1 ≤ m ≤ n, n ≥ 2, 0 < t ≤ n^{−6}. Then Σ_jΣ_{i≠j}log(|z_i−z_j|+t) ≤ m log(4e²m³)+3. In particular Π_{i≠j}(|z_i−z_j|+t) ≤ C_1n³ for some j, C_1 an absolute constant.*

Proof. Let s = n^{−4} ≤ 1/4. By Lemma 2, E^s is contained in the union of E, the bounded components of its complement and {g_E ≤ log(1+2√s)}. This set has the capacity 1+2√s. Also E^s is connected. By Lemmas 1 and 3 the sum is ≤ m²log(1+2n^{−2})+m log(4e²m³)+m²n^{−2} ≤ m log(4e²m³)+3. ∎

**Lemma 5.** *Let p be a polynomial of degree n ≥ 2, G a component of Λ_p, z_0 ∈ G. Then m(G) ≤ π·e⁴n⁴/|p'(z_0)|².*

Proof. Let κ be the capacity of the closure of G. By Lemma 2 and the Bernstein–Walsh inequality |p| ≤ (1+2/n)^n ≤ e² on the disc |z−z_0| ≤ κ/n². So |p'(z_0)| ≤ e²n²/κ. Use m(G) ≤ πκ² (Pólya). ∎

Every component of Λ_p contains a zero of p.

## 2. Proof of (d) and of the first part of (a)

(d) For n = 1 the area is π. Let n ≥ 2, p ∈ P_n(K), s = n^{−2} ≤ 1/4 and t = 1/(250n³). By Lemma 2, as in the proof of Lemma 4, cap K^s ≤ 1+2/n, and K^s is connected. By Lemmas 1 and 3,

    Σ_jΣ_{i≠j}log(|z_i−z_j|+t) ≤ n(n−1)log(1+2/n)+n·log(4e²n³)+n⁴t ≤ n(2+log(4e²n³)+1/250).

So there is a zero z_j with Π_{i≠j}(|z_i−z_j|+t) ≤ 4e^{4.004}n³. For |z−z_j| < t we get |p(z)| ≤ t·4e^{4.004}n³ = 4e^{4.004}/250 < 0.88. So m(Λ_p) ≥ πt². ∎

(This proof is due to a referee, another instance of the same model; the first version had n^{−12} for large n.)

(a), first part. A_n(K) ≤ π for cap K = 1 (every Λ_p has area ≤ π by Pólya's theorem). For the other direction: cap K^s > 1 for s > 0, because K^s contains an open subset of the unbounded component of C∖K. So P_n(K) ⊂ P_n(K^s) and Theorem 3.3 of [GR], which says (1/n)log A_n(K') → −2 log cap K' for compact K' with cap K' > 1, give lim sup(−log A_n(K))/n ≤ 2 log cap K^s; this tends to 0 for s → 0. The same follows directly from Lemma 1: let 0 < s < 1, t = s², p ∈ P_n(K). By Lemma 1 there is a zero z_j with Σ_{i≠j}log(|z_i−z_j|+t) ≤ (n−1)log d_n+ns, d_n = V_n(K^s)^{2/(n(n−1))}. As before Λ_p contains the disc about z_j with radius min(s²,½exp(−(n−1)log⁺d_n−ns)). So lim sup (−log A_n(K))/n ≤ 2(log cap K^s+s), because d_n → cap K^s ≥ 1. For s → 0, cap K^s → cap K = 1. ∎

## 3. Proof of (b)

Let g = g_E, ν = ν_E. As E is connected with more than one point, it is regular: g is continuous with g = 0 on E.

**Lower bound for the area.** Let p_n ∈ P_n(K), and suppose that m(Λ_{p_n}) ≤ exp(−2(g(a)+5η)√n) for infinitely many n, where 0 < η. We consider only these n and pass to subsequences.
*The zeros are distributed like ν.* Let μ_n be the normalised counting measures of the zeros and let μ_n → μ weakly. If μ ≠ ν, then ∫U_μdμ < 0, so U_μ < 0 at some point, and U_μ < −c on a closed disc B, by upper semicontinuity. Then lim sup max_B U_{μ_n} ≤ max_B U_μ (this is the argument of [GR], Proposition 3.4), so |p_n| < 1 on B for large n, a contradiction. So μ_n → ν. Let k be the multiplicity of the zero a and q = p_n/(z−a)^k, m = n−k. As ν({a}) = 0 and a is isolated in K, k = o(n), and (1/n)log|q| → g uniformly near a.

*Case k ≥ √n.* Let δ_n = exp(−(g(a)+3η)n/k) → 0. For |z−a| ≤ δ_n and large n, log|p_n(z)| ≤ k log δ_n+n(g(a)+2η) < 0. So m(Λ_{p_n}) ≥ πδ_n² ≥ π exp(−2(g(a)+3η)√n), a contradiction for large n.

*Case k < √n.* Let t = exp(−(g(a)+3η)√n), and let z_1,…,z_m be the zeros in E. By the weak convergence Σ_j log(|z_j−a|+t) = m(∫log|z−a|dν(z)+o(1)) = m(g(a)+o(1)). Add k times this to the inequality of Lemma 4: there is j with

    Σ_{i≠j}log(|z_i−z_j|+t)+k log(|z_j−a|+t) ≤ C+3 log n+k(g(a)+o(1)) ≤ (g(a)+2η)√n

for large n. So |p_n(z)| ≤ t·exp((g(a)+2η)√n) < 1 for |z−z_j| < t, and m(Λ_{p_n}) ≥ πt², a contradiction.

**Upper bound for the area.** Let k = ⌈√n⌉, m = n−k. Choose z_1,…,z_m ∈ E such that Π_{i<j}|z_i−z_j|·Π_j|z_j−a|^k is as large as possible, and p(z) = (z−a)^kq(z), q(z) = Π_j(z−z_j). The z_j are distinct.

(2) *|p'(z_j)| ≥ exp(k g(a)) for every j.* Let Q(z) = (z−a)^kΠ_{i≠j}(z−z_i). By the choice of the points |p'(z_j)| = |Q(z_j)| = max_E|Q|. Let g(·,a) be the Green function of the unbounded component Ω of the complement of E in the sphere with pole at a. The function log|Q|+k g(·,a)−(n−1)g is subharmonic in Ω after the removal of the singularities at a and ∞. Its boundary values are ≤ log max_E|Q|, and at ∞ it has the value k g(∞,a) = k g(a), because Q is monic and cap E = 1. The maximum principle gives (2).

(3) *The normalised counting measures of z_1,…,z_m converge to ν.* Comparison with the points that realise V_m(E) ≥ 1 gives Π_{i<j}|z_i−z_j| ≥ (d/D)^{km}, d and D the smallest and the largest distance from a to E. So (2/m²)Σ_{i<j}log|z_i−z_j| ≥ −(2k/m)log(D/d) → 0. Every weak limit σ therefore satisfies ∫U_σdσ ≥ 0, and σ = ν.

By (2) and Lemma 5 the components of Λ_p that contain some z_j have together an area ≤ πe⁴n⁵exp(−2k g(a)). Let 0 < η < g(a)/2 and ρ_n = exp(−(g(a)−2η)n/k) → 0. By (3), |q(z)| ≥ exp((g(a)−η)n) for |z−a| = ρ_n and large n, so |p(z)| ≥ ρ_n^k·exp((g(a)−η)n) > 1 on this circle. So the component that contains a has an area ≤ πρ_n². As n/k ≥ √n−1, A_n(K) ≤ exp(−2(g(a)−3η)√n) for large n. ∎

## 4. A construction, and the second part of (a)

Let I = [−2,2] and T_m(2cos θ) = 2cos mθ. T_m is monic with zeros x_j = 2cos θ_j in I, and |T_m'(x_j)| = m/sin θ_j ≥ 1.

**Lemma 6.** *Let a_1,…,a_M ∈ [5,6] be distinct, ℓ ≥ 1, k = Mℓ ≤ n/2, S = max_iΣ_{i'≠i}log(2/|a_i−a_{i'}|). If ℓS ≤ n/8, then p = T_{n−k}(z)Π_i(z−a_i)^ℓ satisfies*

    m(Λ_p) ≤ πe⁴n⁵·9^{−k}+πM·exp(−2n/(5ℓ)).

Proof. At a zero x_j of T_{n−k}, |p'(x_j)| ≥ Π_i|x_j−a_i|^ℓ ≥ 3^k. Lemma 5 gives the first term. Let ρ = exp(−n/(5ℓ)) and |z−a_i| = ρ. All terms of the sum S are positive, so |a_i−a_{i'}| ≥ 2exp(−n/(8ℓ)) ≥ 2ρ and |z−a_{i'}| ≥ |a_i−a_{i'}|/2. Also |T_{n−k}(z)| ≥ 2^{n−k} ≥ 2^{n/2}, because |z−x_j| ≥ 2. So log|p(z)| ≥ −n/5+(n/2)log 2−ℓS ≥ n(−0.2+0.34−0.125) > 0. So the component that contains a_i lies in the disc |z−a_i| < ρ. ∎

*Proof of (a), second part.* Let ε_n → 0. For s ≥ 1 let N_s be a power of 2, to be chosen, λ_s = 4^{−s} and E_s = {5+λ_s(1+i/N_s) : 0 ≤ i < N_s}. Let K = I ∪ {5} ∪ ⋃_sE_s; this is compact, and cap K = 1.
Let M ≤ N_s be a power of 2. E_s contains M points a_i with |a_i−a_{i'}| = |i−i'|λ_s/M, 0 ≤ i < M. With i!(M−1−i)! ≥ ((M−1)/(2e))^{M−1} we find S ≤ (M−1)log(8e/λ_s) ≤ 5sM. If n ≥ 40s and M is the largest power of 2 with M ≤ n/(40s), Lemma 6 with ℓ = 1 applies (if M ≤ N_s). As M ≥ n/(80s),

    (4)   A_n(K) ≤ Cn⁵·exp(−2M) ≤ Cn⁵·exp(−n/(40s)).

Let s(n) be the largest integer s ≥ 1 with s ≤ √n/40 and s·sup_{n'≥n}|ε_{n'}| ≤ 1/80; it exists for large n, is nondecreasing and tends to ∞. Choose N_s ≥ max{n : s(n) = s}. Then (4) holds for all large n with s = s(n). Here n/(80s) ≥ ε_nn and n/(80s) ≥ √n/2 ≥ log(Cn⁵) for large n. So A_n(K) ≤ exp(−ε_nn). ∎

## 5. Proof of (c)

For α = 1/2 use (b). Let 1/2 < α < 1, β = (1−α)/(2α−1) > 0; then α = (1+β)/(1+2β). Let a_0 = 5, a_i = 5+exp(−i^β) for i ≥ 1, and K = I ∪ {a_0,a_1,a_2,…}.

**Upper bound for the area.** For 1 ≤ i < i' ≤ M, |a_i−a_{i'}| ≥ exp(−i^β)(1−exp(i^β−(i+1)^β)) ≥ (c/M)exp(−M^β). So S ≤ CM^{1+β} for a_1,…,a_M. Let M = ⌊c_1n^{1/(1+2β)}⌋ and ℓ = ⌊√(n/M)⌋. Then ℓS ≤ C√n·M^{1/2+β} ≤ Cc_1^{1/2+β}n ≤ n/8 if c_1 is small, and k = Mℓ ≤ √(nM) ≤ n/2 for large n. Also k and n/ℓ are ≥ c√(nM) ≥ c·n^α, because (1+1/(1+2β))/2 = α. Lemma 6 gives −log A_n(K) ≥ c·n^α.

**Lower bound for the area.** Let p ∈ P_n(K) and m(Λ_p) = π·exp(−2ω). We show ω ≤ C·n^α. We may suppose ω ≥ 6√n, and ω ≤ n by (a), n large. Let δ = 2exp(−ω) ≤ n^{−6}. For no zero z of p is the disc |w−z| < δ contained in Λ_p. Let k_i be the multiplicity of the zero a_i, k = Σk_i, and let x_1,…,x_m be the zeros in I. Two different points of {a_0,a_1,…} have a distance < 1/2, so m ≥ 1 (otherwise |p| ≤ δ on the disc of radius δ about a zero).

(5) *k ≥ ω/3.* By Lemma 4 there is j with Π_{i≠j}(|x_i−x_j|+δ) ≤ Cn³. In the disc of radius δ about x_j, |p| ≤ δ·Cn³·9^k. So ω ≤ C+3 log n+k log 9, and (5) follows, since log 9 < 2.2.

(6) *If k_i ≥ 1, then k_i ≤ 3n/ω and Σ_{i'≠i}k_{i'}log(1/(|a_i−a_{i'}|+δ)) ≤ n log 9.* In the disc of radius δ about a_i, |p| ≤ δ^{k_i}·9^n·Π_{i'≠i}(|a_i−a_{i'}|+δ)^{k_{i'}}, and the factors of the last product are ≤ 1. As |p| ≥ 1 somewhere in the disc, k_i(ω−log 2) ≤ n log 9 and the second inequality follow.

Let B = 3n/ω. By ω ≥ 6√n and (5), B ≤ ω/12 ≤ k/4. In particular k_0 ≤ k/4. Let i_0 ≥ 1 be the smallest index with k_1+…+k_{i_0} ≥ k/4. Then k_{i_0} ≥ 1, i_0 ≥ k/(4B) ≥ ω²/(36n), and the indices i' = 0 and i' > i_0 have together the multiplicity ≥ k−k/4−B ≥ k/2. For these i', |a_{i_0}−a_{i'}| ≤ exp(−i_0^β), so log(1/(|a_{i_0}−a_{i'}|+δ)) ≥ min(i_0^β,ω−log 2)−log 2. The other terms of the sum in (6) are ≥ 0. So (6) gives

    min(i_0^β, ω−log 2) ≤ log 2+(2/k)·n log 9 ≤ 1+14n/ω ≤ 15n/ω.

If the minimum is ω−log 2, then ω² ≤ Cn. Otherwise (ω²/(36n))^β ≤ 15n/ω, that is ω^{1+2β} ≤ Cn^{1+β}, ω ≤ Cn^α. ∎

## 6. Remark: Fekete polynomials of segments

[GR] show that for cap K > 1 the Fekete polynomials are asymptotic minimisers (the limit of (1/n)log of the area), and that they are not minimisers for some disconnected K. "It would be of interest to know if they are minimzers when the set K is connected."

**Proposition.** *Let K = [−2t,2t], t > 1, n ≥ 4 and t^n > 3072(n−1)⁶. The Fekete polynomial f of degree n of K satisfies m(Λ_f) > A_n(K).*

So for every t > 1 this holds for all large n.

Proof. Put N = n−1. Let x_1 < … < x_n be the Fekete points of [−1,1]: the zeros of (1−x²)P_N'(x), P_N the Legendre polynomial. Let f_0 = Π(x−x_j), ℓ_j the Lagrange polynomials; |ℓ_j| ≤ 1 on [−1,1]. By Markov's inequality |ℓ_j'| ≤ N² and |ℓ_j''| ≤ N⁴, so consecutive x_j have a distance ≥ 1/N². From ((1−x²)P_N')' = −N(N+1)P_N we get f_0'(x_j)^{−2} = c·w_j, w_j = P_N(x_j)^{−2}, with c independent of j. So w_1 = w_n = 1, and w_j > 1 otherwise. The weights of the Gauss–Lobatto formula are 2/(N(N+1)P_N(x_j)²) and have the sum 2, so W := Σw_j = N(N+1).

Let x_k, k = n−1, be the largest interior point, 0 ≤ h ≤ 1/(8N²), and let f_h have the zeros of f_0 with x_k replaced by x_k+h. For j ≠ k, f_h'(x_j) = f_0'(x_j)(1−h/(x_j−x_k)), and f_h'(x_k+h) = f_0'(x_k)ℓ_k(x_k+h), where ℓ_k'(x_k) = 0. With (1−y)^{−2} ≤ 1+2y+8y² for |y| ≤ 1/2 the sum Φ(h) = c^{−1}Σ_zeros (f_h')^{−2} satisfies

    Φ(h) ≤ W−2hG+8N⁴h²W,   G = Σ_{j<k}w_j/(x_k−x_j)−1/(1−x_k) = Σ_{j<k}(w_j−1)/(x_k−x_j),

because Σ_{j≠k}1/(x_k−x_j) = ℓ_k'(x_k) = 0. The function P_N²+(1−x²)P_N'²/(N(N+1)) has the derivative 2xP_N'²/(N(N+1)), so P_N(x_j)² increases with |x_j| on the interior points, and w_k is the smallest interior w_j. So w_k ≤ (W−2)/(n−2) = n+1, and G ≥ ½(W−w_k−1−(n−2)) ≥ ½((n−1)²−(n+1)) = n(n−3)/2 ≥ W/6. With h = G/(8N⁴W) ≤ 1/(8N²) we get Φ(h) ≤ W(1−G²/(8N⁴W²)) ≤ W(1−1/(288N⁴)).

Let f and p be the monic polynomials with the zeros 2t·(zeros of f_0) and 2t·(zeros of f_h). Then Σ|p'|^{−2} ≤ (1−1/(288N⁴))Σ|f'|^{−2}, sums over the zeros.
*Critical values.* On [−2,2] (the case t = 1) |f'| ≥ 1 at the zeros, because it is the maximum of a monic polynomial on a set of capacity 1. In the gap between x_j and x_{j+1}, j < k, take x = x_j+1/(2N²), and in the last gap x = 1−1/(2N²) = x_n−1/(2N²). These points are also in the corresponding gaps of f_h, their distance from x_k is ≥ 1/(2N²), and |ℓ_j(x)| ≥ 1/2 (ℓ_n for the last gap), |1−h/(x−x_k)| ≥ 3/4. So all critical values of f and p have modulus ≥ r := t^n·(1/N²)·½·¾ = 3t^n/(8N²). By hypothesis r > 1152N⁴ > 1.
*Areas.* So for the level r (and 1) every component contains exactly one zero and is mapped conformally onto a disc. If φ is the inverse map on the component of a zero z, the area formula gives the area ≥ π|φ'(0)|² = π|f'(z)|^{−2} for the components of Λ_f, and the growth theorem for univalent functions (Lemma 4.3 of [GR]; the coefficient bounds |a_n| ≤ n of de Branges, Acta Math. 154 (1985), 137–152, give the same area bound) gives the area ≤ π(1−1/r)^{−4}|p'(z)|^{−2} for those of Λ_p. So m(Λ_p)/m(Λ_f) ≤ (1−1/(288N⁴))(1−1/r)^{−4} < 1, because (1−1/r)⁴ ≥ 1−4/r > 1−1/(288N⁴). ∎

For n = 2 there is no interior point and for n = 3 G = 0, so the argument gives nothing. The closed disc, with the Fekete polynomials z^n−R^n, is not treated.

## 7. What is computational, and limits

The proof is by hand. `code/check.py` is a numerical sanity check of the constants (Lemmas 3, 4 and 6, (2), and the inequalities of section 6); nothing depends on it.

Not determined here: which rates between 1/log n and exp(−c√n) occur; the best exponent in (d), which is between 8/7 and 6; the constants in (c). For E ∪ {a} the factor exp(o(√n)) in (b) is not made explicit. [GR] state (Remark 4.2) a lower bound c/n for A_n([−2,2]), with a proof to appear; the result of Nistal quoted in section 0 (conjectures.nist.al, item ghra-interval-lemniscate-area) refutes it. Neither is used here.
