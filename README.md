# Erdős problem 1040: how fast the minimal lemniscate area decays for sets of capacity one

Problem 1040 asks whether the infimum of the area of {|p| < 1}, over monic polynomials with zeros in a set K, is determined by the capacity of K and is 0 for capacity ≥ 1. Both questions are answered by others (Feng et al.; Ghosh and Ramachandran, arXiv 2604.03036; Tzachristas, arXiv 2609.06050).
Ghosh and Ramachandran also ask which rates of decay are possible for capacity 1. That other rates than 1/n and 1/log n occur was first shown in the repository the-omega-institute/trureturing (pull request 15447).
This folder determines how fast the decay can be: any rate slower than exponential can be exceeded, no exponential rate occurs, connected sets decay at most like a power of n, and a connected set of capacity 1 with one additional point a in the unbounded component of its complement has −log A_n ~ 2g(a)√n.

* `PROOF.md`: statement, what was known, complete proof by hand.
* `code/check.py`: numerical sanity check of the constants, with controls.
* `sh run_all.sh [python]` (or `PYTHON=… sh run_all.sh`): runs it; needs numpy and mpmath; under a minute; non-zero exit on failure.

The proof does not depend on the program.

## Use of AI

The proof, the code and the text were written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo.
No human mathematician has checked the proof.
