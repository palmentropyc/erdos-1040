# 1040 working notes

## Target
Problem 1040 itself is answered by others (first question: no; second question: yes). Printed questions in Ghosh, Ramachandran, "A note on the Erdos minimal area problem", arXiv 2604.03036v3 (27 Aug 2026):
1. Section 4: "It will be interesting to determine whether A_n(K) can only decay like 1/n or 1/log n, or whether other rates are possible." (capacity 1)
2. After Proposition 3.6: "While the above proposition proves that Fekete polynomials are not area minimizers in general, it would be of interest to know if they are minimzers when the set K is connected. We leave this as an open question."
Both have a public yes/no answer that is not ours (next section). What is new here is the determination of the possible speed of decay (parts (a)-(d) of the theorem) and the extension of the answer to question 2 to all segments of capacity > 1 and all large n.

## Earlier answers (found on 28 Dec at 08:55, after a first version of the argument was on paper)
- the-omega-institute/trureturing, pull request 15439 (11 Oct 2026, Lean): question 2, K = [-20,20], n = 4, competitor with zeros +-20, +-10.
- the same, pull request 15447 (11 Oct 2026, Lean): question 1, K = closed unit disc with the point 4, A_n(K) <= 20 pi 2^(-k) for n = k^2+k+1. The dossier in it mentions an argument, "unformalized" and "not independently checked", for pi/(4n^2) 36^(-sqrt n) <= A_n(K) <= 48 pi 2^(-sqrt n), and lists as open: "Which rates occur if K is connected?" and "Is every rate between stretched-exponential decay and 1/log n realized by a capacity-one compact?" Read: both PR pages, the dossier, the two issues 15369 and 15381. The Lean files were not checked.
- lean4human repositories (9 Dec 2026) L4H-...-GhoshRamachandranConnectedFeketeLemniscateArea (two) and L4H-...-GhoshRamachandranCapacityOneLemniscateAreaDecay: import these results.
Our part (b) contains the bounds of that dossier up to the factor exp(o(sqrt n)) and gives the constant (log 16 for that K). Parts (a), (c), (d) are not mentioned there. The second open question of the dossier (rates between 1/log n and exp(-c sqrt n)) is not answered here; part (d) is a partial answer to the first.

## Submissions of others (ops list regenerated on 28 Dec)
- pkvhyd (15 Dec 2026, EXPOSITION; Colby J, github.com/Jxstrr0/Kelbo-Research): a verification of published claims that the infimum is 0 for every closed infinite set of transfinite diameter >= 1. The submission page and its review were read, the document was not. Nothing on rates of decay or Fekete polynomials. Our result is not contained in it.
- No submission on 116. Working report of the site on 1040 (PARTIAL): reduction to capacity one, exact area of the Chebyshev lemniscates on [-2,2]; nothing on rates for other sets.

## Sources opened
- arXiv 2604.03036v3: read completely except the proof of Theorem 3.3.
- arXiv 2609.06050v1 (Tzachristas): introduction and section headings read, text searched for rate, decay, Fekete, exponential, open. It says that the construction gives no "uniform rate of decay in the degree".
- arXiv 2503.18270 (Krishnapur, Lundberg, Ramachandran): statements on the unit disc read; Theorems 6 and 7 and Proposition 14 treat general K of capacity 1 (no rates that contain ours). Its introduction quotes Pommerenke's bounds: inradius >= c/n^2, area >= c/n^4 for the unit disc.
- arXiv 2609.06461 (Geng, Qiu): section 2. Their matched-product inequality (unit disc) could replace Lemma 4 for the disc; not used.
- Zenodo 24968764 (A. Henriksson, title "1040", 8 Dec 2026): theorem that A_n(F) -> 0 iff the transfinite diameter is >= 1; no rates.
- arXiv 2606.17097v1 (Pendyala): abstract and introduction read, text searched for connected, capacity, compact. Sharp order 1/log n for the closed disc and the unit circle; no other sets.
- rjwalters/lean-genius, Proofs/Erdos1040OQ03*.lean: headers read.
- conjectures.nist.al: list of items searched (ghra-interval-lemniscate-area: n A_n([-2,2]) has lower limit 0, against Remark 4.2 of the paper; klr-subunit-area-exact-leading; ghra-capacity-one and others on the number of components). None on the rates here.
- NOT opened: Erdos, Herzog, Piranian 1958; Erdos, Netanyahu 1973; Feng et al. (quoted from the papers above).
- Textbook facts used without a source: capacity, Green function, equilibrium measure, Bernstein-Walsh, Faber polynomials, growth and distortion of univalent functions, area <= pi cap^2, Hadamard, Gauss-Lobatto weights, Fekete points of a segment.

## Searches (28 Dec)
DataCite: minimal lemniscate area capacity one decay rate; Fekete polynomials area minimizers lemniscate interval; Erdos minimal area problem polynomial lemniscates; area of polynomial lemniscates zeros in compact set capacity; lemniscate connected compact capacity one area lower bound; polynomial lemniscate isolated point capacity one stretched exponential; monic polynomials zeros in compact set area lemniscate decay rate; minimal area lemniscate Fekete points weighted; inradius polynomial lemniscate connected set capacity; transfinite diameter lemniscate area Erdos Herzog Piranian. The collection Zenodo 25708326 (T. Rudd, Working Notes) matches several queries; its long description was searched for lemniscate, 1040, capacity one, Fekete, transfinite: one hit, on another subject.
GitHub: ghprior 1040 (Fekete), ghprior 116 (capacity one), ghtree 1040, names (lemniscate area, minimal area polynomial, erdos 1040, fekete lemniscate, transfinite diameter area, capacity one, area decay, ghosh ramachandran, lemniscate decay, capacity lemniscate), issues and pull requests (eleven wordings; the search limit was hit twice), issues of 1337isnot1337/solved-conjectures (lemniscate, Fekete, Ghosh Ramachandran, minimal area, capacity). Web: two searches. ztitle 1040.
Hexagon (local index and live API, run at 09:20, after the READY message): lemniscate; transfinite diameter or capacity one with polynomial; Fekete; Ghosh with Ramachandran or area; 1040; monic polynomial with area; minimal area. Nothing on minimal lemniscate areas.

## Doubts and limits
- Most delicate places: part (b), case k >= sqrt n (uniform convergence of the potentials near a), and part (c), the choice of i_0.
- Part (d) is elementary; the exponent 6 (12 in the first version) is probably not best, and it cannot be below 8/7 (Nistal). A bound of this kind for connected sets may be known to specialists; I found it nowhere.
- Remark 4.2 of the paper (lower bound c/n for [-2,2]) and the item of conjectures.nist.al contradict each other; neither is used.
- check.py is a sanity check: (A) Lemma 4 for five kinds of point sets, (B) inequality (2) for weighted Fekete points on [-2,2] and the approach to 2g(a), (C) Lemma 6 for 15 configurations, (D) the inequalities of section 6 for n <= 40. It passed at the first run. Not tested: parts (a), (c) lower bound, (d) as statements.

## Review before publication
A second AI agent of the same campaign derived every step again on 28 Dec and searched for earlier work. No error found. Its own programs (machine 4): (b) for the disc with the point 4, n = 9..324, -log(area)/sqrt n rises from 2.08 to 2.72 (limit log 16 = 2.773), best multiplicity sqrt n - 1; (c) a linear programming model gives exponents 0.668 and 0.601 for beta = 1 and 2 (claimed 0.667, 0.600); section 6 by direct areas for n = 4, 5, 6, 8, 12. (a) was not tested numerically by anybody.
Changes made:
- The first half of (a) is a one-line consequence of Theorem 3.3 of Ghosh and Ramachandran. The first version did not say so. Checked in the paper: the theorem holds for every compact set of capacity > 1.
- Nistal's bound n^(-8/7) for [-2,2] and Pommerenke's c/n^4 for the disc are cited. I opened the page conjectures.nist.al/results/ghra-interval-lemniscate-area and the introduction of 2503.18270; Pommerenke 1961 was not opened.
- Credit to pull request 15447: k >= 2, the order sqrt n and the balance k ~ sqrt n. Compared with the text of the patch.
- (d): the referee's shorter proof with n^(-6) for all n >= 1 replaces n^(-12) for large n. I recomputed it: s = n^(-2), t = 1/(250 n^3), cap K^s <= 1+2/n, exponent 2+log(4e^2 n^3)+1/250, final factor 4 e^4.004/250 = 0.877 < 1.
- Wording in body.md, README.md and at the end of section 6.
Slack of the program noted by the referee: in test (B) a value of g that is 2 per cent too large still passes; the control with Chebyshev points fails as it should.
