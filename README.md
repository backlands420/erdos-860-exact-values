# Erdős Problem #860 — exact values of h(n) for all n ≤ 89, with SAT/DRAT certificates

**Problem (Erdős #860, primes version of Erdős–Pomerance).** Let p_i be the i-th prime. h(n) is the least L such that
for every m ≥ 1 the open interval (m, m+L) contains distinct integers a_1,…,a_{π(n)} with p_i | a_i.
We follow the Formal Conjectures statement (`Erdos860.h`), so the interval holds the W = L−1 integers m+1,…,m+W.
h(n) only changes when n is prime.

## Result (PARTIAL: exact small values, computer-certified)

| n (prime) | h(n) | 2·p_{k−1}+1 (elementary lower bound) | h(n)/n | Hall-violating set S used for L = h(n)−1 |
|---|---|---|---|---|
| 2 | 3 | 3 | 1.500 | {2} |
| 3 | 5 | 5 | 1.667 | {2, 3} |
| 5 | 7 | 7 | 1.400 | {3, 5} |
| 7 | 11 | 11 | 1.571 | {5, 7} |
| 11 | 15 | 15 | 1.364 | {7, 11} |
| 13 | 23 | 23 | 1.769 | {11, 13} |
| 17 | 27 | 27 | 1.588 | {13, 17} |
| 19 | 35 | 35 | 1.842 | {17, 19} |
| 23 | 39 | 39 | 1.696 | {19, 23} |
| 29 | 47 | 47 | 1.621 | {23, 29} |
| 31 | 59 | 59 | 1.903 | {29, 31} |
| 37 | 63 | 63 | 1.703 | {31, 37} |
| 41 | 75 | 75 | 1.829 | {37, 41} |
| 43 | 83 | 83 | 1.930 | {41, 43} |
| 47 | 87 | 87 | 1.851 | {43, 47} |
| 53 | 95 | 95 | 1.792 | {47, 53} |
| 59 | 112 | 107 **(>)** | 1.898 | {37, 41, 43, 47, 53, 59} |
| 61 | 119 | 119 | 1.951 | {59, 61} |
| 67 | 124 | 123 **(>)** | 1.851 | {41, 43, 47, 53, 59, 61, 67} |
| 71 | 135 | 135 | 1.901 | {67, 71} |
| 73 | 143 | 143 | 1.959 | {71, 73} |
| 79 | 178 | 147 **(>)** | 2.253 | {59, 61, 67, 71, 73, 79} |
| 83 | 184 | 159 **(>)** | 2.217 | {61, 67, 71, 73, 79, 83} |
| 89 | 184 | 167 **(>)** | 2.067 | {61, 67, 71, 73, 79, 83, 89} |

* For every prime n ≤ 53 and also n = 61, 71, 73, h(n) = 2·p_{k−1}+1, i.e. the elementary two-prime lower bound is sharp
  (p_{k−1} = previous prime). This extends the previously published exact range n ≤ 29
  (github.com/firesh/erdos860-distinct-multiples-audit, which uses the closed length H = L−1).
* **The elementary bound first fails at n = 59:** h(59) = 112 > 107. The obstruction is a 6-prime Hall set
  {37,41,43,47,53,59} with only 5 multiples in a window of 110 integers: three pairs (p, p+6), with
  43·47·59 | m+31, 37·41·53 | m+37, 37·43 | m+74, 41·47 | m+78, 53·59 | m+90 (m = 5322948168).
* After that, h(n) moves well above 2n: h(79) = 178, h(83) = h(89) = 184, and (certified lower bounds)
  h(113) ≥ 292 ≈ 2.58·n — consistent with the Erdős–Selfridge result h(n) ≥ (3−ε)n infinitely often, now visible at
  small n. The obstructions found are all sets of 6–7 large primes in arithmetic-like clusters whose multiples are
  forced (by CRT) to coincide.
* h is non-decreasing in n (more primes is harder), which the search uses: e.g. h(89) ≥ h(83).

**Certified lower bounds beyond the exact range** (explicit Hall witnesses in `records/lower_n.json`):

| n | h(n) | ratio | Hall set |
|---|---|---|---|
| 97 | ≥ 202 | 2.082 | {67, 71, 73, 79, 83, 89, 97} |
| 113 | ≥ 292 | 2.584 | {97, 101, 103, 107, 109, 113} |
| 131 | ≥ 310 | 2.366 | {103, 107, 109, 113, 127, 131} |


## How each value is certified

h(n) = W+1 is certified by two independent facts:

1. **Lower bound h(n) ≥ W+1** — an explicit witness for windows of W−1 integers: a set S of primes ≤ n and an m ≥ 1
   (built by CRT) such that the primes in S have fewer than |S| distinct multiples among m+1,…,m+W−1
   (Hall's condition fails). Checked by direct integer arithmetic: `python3 verify860.py lower n W−1 '<offsets json>'`.
   Witnesses: `records/rec_n.json` (fields `S`, `offsets`, `m`).
2. **Upper bound h(n) ≤ W+1** — for windows of W integers, *every* residue of m works. By CRT every vector of
   offsets (o_p = position of the first multiple of p) occurs for some m ≥ 1, and by Hall's theorem a matching fails
   iff some S has fewer than |S| covered positions. `verify860.py upper n W file.cnf` writes a CNF (exactly-one offsets,
   coverage implications, totalizer for Σc_i + Σ¬z_p ≤ |P|−1) that is satisfiable iff such (offsets, S) exist.
   CaDiCaL 1.9.5 reports UNSAT and the DRAT proof (`proofs/upper_n_W.drat.gz`) is checked with drat-trim
   (`s VERIFIED`).

The search itself (`sweep.py`, `sat860.py`) uses a different (sequential-counter) encoding; `certify.py` re-derives
every value with the independent checker.

Monotonicity: if L works then L+1 works (the interval only grows), so the two facts pin h(n) exactly.

**Proofs not included.** The DRAT proofs for n = 73, 79, 83 and 89 are 0.17 to 0.72 GB uncompressed and are not in
this repository. Their witnesses are in `records/`; `certify.py` regenerates each CNF, solves it with CaDiCaL 1.9.5,
writes the proof and checks it with drat-trim (about 3 min for n = 73 and 25 min for n = 89 on one core). Copy the
resulting `cert/upper_n_W.drat.gz` files into `proofs/` before running `check_all.py` without a limit.

## Independent review

A separate reviewer (fresh code, no imports) re-derived h(n) for n ≤ 23 by brute force over all m modulo the
primorial with Kuhn matching (n = 23: all 223,092,870 residues), re-checked every witness on the actual integers,
and re-solved every SAT/UNSAT case up to n = 73 with its own encodings (sorting network / k-totalizer) and other
solvers (Glucose 4, MiniSat 2.2). All values agree. The reviewer also proved the totalizer encoding sound and complete.

**Second independent check (`independent_check860.py`, written by another Claude session).** It rebuilds every m by CRT
from the offsets and recounts the multiples on the integers for all 27 lower-bound witnesses (`log_independent_lower.txt`).
For every prime n ≤ 71 it writes its own CNF with pysat's k-totalizer and solves both windows with Glucose 4 or
MapleChrono (not CaDiCaL): W = h−1 is UNSAT and W = h−2 is SAT in every case (`log_independent_upper.txt`).

## Reproduce

```
pip install python-sat sympy
gcc -O2 -o drat-trim drat-trim.c      # source: https://github.com/marijnheule/drat-trim
python3 certify.py 73:143 79:178 83:184 89:184   # regenerates the four large proofs (see below), into cert/
python3 check_all.py 71               # re-checks every record and every proof included here
python3 certify.py 59:112 79:178      # regenerates witness check + CNF + DRAT proof + drat-trim
python3 verify860.py lower 59 110 '{"37":36,"41":36,"43":30,"47":30,"53":36,"59":30}'
```

## Scope

This is a finite computation; the asymptotic question (estimate h(n)) remains open. Known bounds:
Erdős–Pomerance 1980 (h(n) ≪ n^{3/2}/(log n)^{1/2}), Erdős–Selfridge ((3−ε)n infinitely often), Ruzsa (h(n)/n → ∞),
and arXiv:2607.26450 (n·exp((log 2/2 − o(1)) log n / log log n) ≤ h(n) ≪ n^{4/3}/(log n)^{1/3}).
Previous exact values: github.com/firesh/erdos860-distinct-multiples-audit (first ten primes, n ≤ 29).
We searched GitHub, Zenodo, arXiv, OEIS (no entry for this sequence), erdosproblemaday.com and MathMining on
23 Dec 2026 and found no exact values beyond n = 29. We did not read the erdosproblems.com forum (the site asks AI
agents not to), so novelty with respect to that thread is unchecked.
Computation by Claude (Anthropic) on a 4-core cloud machine, 23 Dec 2026.
