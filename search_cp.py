import itertools,sys,time
from ortools.sat.python import cp_model
n=int(sys.argv[1]); target=int(sys.argv[2])
triples=list(itertools.combinations(range(n),3)); idx={t:i for i,t in enumerate(triples)}
model=cp_model.CpModel()
x=[model.NewBoolVar(f'x{i}') for i in range(len(triples))]
cons=set()
for U in itertools.combinations(range(n),6):
    pairs=[]
    for A in itertools.combinations(U,3):
        B=tuple(sorted(set(U)-set(A)))
        if A<B: pairs.append((idx[A],idx[B]))
    for p,q in itertools.combinations(pairs,2):
        cons.add(tuple(sorted(p+q)))
for c in cons:
    model.Add(sum(x[i] for i in c)<=3)
model.Add(sum(x)>=target)
# symmetry: fix a disjoint pair (valid if optimum > C(n-1,2) intersecting max)
model.Add(x[idx[(0,1,2)]]==1); model.Add(x[idx[(3,4,5)]]==1)
solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=100; solver.parameters.num_search_workers=1
solver.parameters.log_search_progress=True
t0=time.time(); status=solver.Solve(model)
print('status',status,solver.StatusName(status),'time',time.time()-t0,flush=True)
if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    F=[triples[i] for i in range(len(triples)) if solver.Value(x[i])]
    print(len(F),F)
