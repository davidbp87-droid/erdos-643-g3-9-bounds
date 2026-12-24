# Submission — Erdős Problem #643 (partial, finite case t = 3, n = 9)

**Claim.** 30 ≤ g₃(9) ≤ 36 (equivalently 31 ≤ f(9;3) ≤ 37), where
g₃(n) is the largest family of triples on n vertices with no two
distinct pairs of disjoint triples having the same union. The lower
bound is the classical star-plus-matching family, made explicit and
checked from the definition. The upper bound is Zhang's C(n,2)
(arXiv:2610.34038), cited, not reproved, and conditional on that
preprint. Whether 31 triples exist is left open. The asymptotic
t = 3 problem remains open.

**How to check.** `python3 verify.py` (standard library only)
checks the 30-triple family from the definition and negative
controls. `search_cp.py` + `logs/search.log` document the undecided
CP-SAT search for 31 triples; it is not part of the proof.

**Novelty.** Searches on 24 December 2026 found exact g₃(7), g₃(8)
(July 2026 report) and no determination of g₃(9). Bounded search,
not a proof of priority.

**Disclosure.** Produced with AI assistance (Muse (Meta) Spark 1.3,
with adversarial self-audit; no independent adversarial subagent
review was available in this run), authorised by David Balsa, who
did not personally check the mathematics. Publication consent: yes.
Not peer reviewed. Partial finite result, not a complete solution
of Erdős Problem #643 and not a prize claim.

— David Balsa <davidbp87@gmail.com>

Repository: https://github.com/davidbp87-droid/erdos-643-g3-9-bounds
