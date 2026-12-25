# Submission — Erdős Problem #643 (exposition, finite case t = 3, n = 9)

**Exposition (reframed 2026-12-25; no new result claimed).**
30 ≤ g₃(9) ≤ 34 (equivalently 31 ≤ f(9;3) ≤ 35), where g₃(n) is the
largest family of triples on n vertices with no two distinct pairs
of disjoint triples having the same union. The lower bound is
Füredi's classical star-plus-matching family, made explicit and
checked from the definition. The upper bound is elementary
averaging from g₃(8) = 23: 6|F| ≤ 9·23 = 207, so |F| ≤ 34 — no
need for Zhang's preprint. Whether 31 triples exist is left open.
The asymptotic t = 3 problem remains open.

**How to check.** `python3 verify.py` (standard library only)
checks the 30-triple family from the definition and negative
controls. `search_cp.py` + `logs/search.log` document the undecided
CP-SAT search for 31 triples; it is not part of the proof.

**Novelty.** None claimed: this is exposition of classical /
elementary bounds. Searches on 24 December 2026 found exact
g₃(7), g₃(8) (July 2026 report) and no determination of g₃(9).

**Disclosure.** Produced with AI assistance (Muse (Meta) Spark 1.3,
with adversarial self-audit; no independent adversarial subagent
review was available in this run), authorised by David Balsa, who
did not personally check the mathematics. Publication consent: yes.
Not peer reviewed. Exposition only, not a complete solution
of Erdős Problem #643 and not a prize claim.

— David Balsa <davidbp87@gmail.com>

Repository: https://github.com/davidbp87-droid/erdos-643-g3-9-bounds
