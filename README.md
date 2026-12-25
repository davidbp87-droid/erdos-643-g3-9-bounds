# Erdős Problem #643 — exposition: the triple case at n = 9, 30 ≤ g₃(9) ≤ 34

Erdős Problem #643 asks for the largest size of a t-uniform family
on n vertices with no two distinct pairs of disjoint edges having
the same union; write g_t(n) for this maximum (so the forcing
threshold is f(n;t) = g_t(n) + 1). For t ≥ 4 the exact formula
C(n−1,t−1) + ⌊(n−1)/t⌋ for all n ≥ 2t+1 was registered in December
2026 (Palomar PALOMAR-2026-12-22-000035). For t = 3 the asymptotic
constant is open; exact values g₃(7) = 17 and g₃(8) = 23 are in the
July 2026 working report (https://www.erdosproblemaday.com/report/643).
This note is an **exposition** of the next case, n = 9, reframed
2026-12-25: both bounds are classical/elementary and no new result
is claimed. (An upper bound g₃(n) ≤ C(n,2) is also claimed by Zhang,
arXiv:2610.34038, October 2026, but it is not needed here.)

## Result

    30 ≤ g₃(9) ≤ 34,   i.e.   31 ≤ f(9;3) ≤ 35.

The lower bound is Füredi's classical star-plus-matching family
(all 28 triples through vertex 0, plus {1,2,3} and {4,5,6}),
checked directly from the definition by `verify.py`. The upper
bound is elementary averaging from g₃(8) = 23, with no need for
Zhang's preprint: deleting one vertex from a family F on 9 vertices
leaves a family on 8 vertices, so each deletion has at most 23
triples; each triple of F survives exactly the 6 deletions of
vertices outside it, so 6|F| ≤ 9·23 = 207 and |F| ≤ 34. Whether
a family of 31 triples exists is left open here (CP-SAT and
annealing searches did not decide it within the time budget; see
`logs/search.log`).

## Verification

`python3 verify.py` (standard library only) checks the 30-triple
family from the definition (all pairs of disjoint triples, comparing
unions), the count C(8,2) + ⌊8/3⌋ = 30, and negative controls
(all 84 triples; witness plus {1,2,4}; witness plus {1,4,7} must all
be rejected). Output: `logs/verify.log`, ending in `ALL CHECKS PASS`.

`search_cp.py` is the CP-SAT encoding used to search for 31 triples
(OR-Tools; one constraint x_A+x_B+x_C+x_D ≤ 3 per forbidden
quadruple). It is not needed for verification of the lower bound.

## Novelty check

No novelty is claimed (reframed as exposition, 2026-12-25): the
star-plus-matching lower bound is classical (Füredi 1984) and the
upper bound 34 is the elementary averaging argument from
g₃(8) = 23 above, without Zhang. Searches on 24 December 2026 found
exact g₃(7), g₃(8) (July 2026 report), the t ≥ 4 exact formula
(Palomar, 22 Dec 2026), and no determination of g₃(9); the content
here is only the explicit n = 9 packaging and the documented
undecided 31 case. The asymptotic t = 3 problem remains open; no
prize is attached.

## Disclosure

Prepared with AI assistance (Muse (Meta) Spark 1.3, with adversarial
self-audit; no independent adversarial subagent review was available
in this run) at the authorisation of David Balsa, who did not
personally check the mathematics. Publication consent: yes. Not peer
reviewed. Exposition only — not a new result, not a complete solution of
Erdős Problem #643 and not a prize claim.

Repository: https://github.com/davidbp87-droid/erdos-643-g3-9-bounds
