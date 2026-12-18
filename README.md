# Semion swaps and the two-primary stacking relations

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST). Equal contributions (50% each): supervision and computational resources.

[Research note, 20 pages](proof.pdf) · [Text](proof.md) · [Research log](log.md) · [34 redacted timed tool excerpts and call summaries](trace.jsonl)

We ask whether any nonempty finite stack of the specified anisotropic odd-prime pairs, optionally with one three-fermion factor, is stably trivial by an **unrestricted** bounded-spread isomorphism. The problem remains open here. It is the residual independence test of sections 1 and 16.

The proposed results for review use [Chen et al.](https://arxiv.org/pdf/2610.18953v1), [Kwan–Long–Haah](https://arxiv.org/pdf/2612.04519v1) and [Yang](https://arxiv.org/pdf/2610.40235v2) as specified in the note. For the concrete invertible subalgebras S (semion), C (four-state) and F (three-fermion), the arguments give 4S = F, 2C = 2S and half-plane invariants [2], [1] for S, C respectively. Thus the two-primary subgroup for these models is Z/8 plus Z/2. This is not an assumption of a general equivalence of topological and microscopic classifications.

## Check the work

Use unoptimized Python 3.12 from this directory. The scripts use only the standard library. All except the last work offline with no other inputs.

~~~sh
python3 -B signs.py
python3 -B clock.py
python3 -B flips.py
python3 -B residual.py
python3 -B figure.py
~~~

- [signs.py](signs.py) implements the sign-sector enumeration of sections 8, 9 and 17. It checks scalar phases as well as remaining bond masks. Includes deliberately incorrect formulas. [Output](signs.out).
- [clock.py](clock.py) works independently in the order-four or order-eight parent clock representation with Laurent shift patterns. It expands spectral functions with exact dyadic cyclotomic arithmetic; no floating-point tolerances. It also rechecks the decomposition, shifted panel matrix, common constraints and mate signs. [Output](clock.out).
- [flips.py](flips.py) exercises the auxiliary qubit and involution corrections of sections 12 and 14 on three sites. It tests all three-edge commutation patterns with exponents −1, 0 or 1, all correction orders and sign sectors, and an uncorrected control. [Output](flips.out).
- [residual.py](residual.py) reduces stacks to the residual question. [Output](residual.out). With arguments give signed counts of S and C, then one `p:k` for each odd-prime factor in the notation of Yang. For example `python3 -B residual.py 4 0 3:1 3:1 5:1 5:-2` returns `('unresolved', (1, [3, 5]))`: one three-fermion factor and the two remaining anisotropic pairs. Status labels are implications of the note, not an independent verifier of its theorems.
- [figure.py](figure.py) compares the four shifted generators against all the Pauli strings of the upper row of Fig. 1 of Kwan, Long and Haah. It reads only the relevant TeX file from the [v1 source archive](https://arxiv.org/src/2612.04519v1), checks the SHA-256 before parsing and never executes archive content. Pass the archive path as the sole argument for offline use. [Output](figure.out).

The infinite-plane arguments, locality in both directions and the imported structural inputs require expert review. The finite checks are not a solution of the remaining independence test.

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, proofs, verification, programming and writing. PDF produced with Pandoc and pdfLaTeX using [layout.tex](layout.tex). Original text and data CC BY 4.0, original code Apache-2.0. Earlier results and input data are credited in the note.
