#!/usr/bin/env python3
"""Fast version: per bootstrap resample compute group metrics once."""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# reuse load/metrics/sel from reanalysis_original.py without running its main body:
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reanalysis_original.py")).read()
head = src.split("results={}")[0]
exec(head)

def boot(rows, group_defs, specs, B=1000, seed=20261230):
    """group_defs: name->kw dict for sel(); specs: name->(groupA,groupB,metric)"""
    from collections import defaultdict
    by_graph=defaultdict(list)
    for r in rows: by_graph[r["graph_id"]].append(r)
    graphs=list(by_graph); rng=random.Random(seed)
    samples={n:[] for n in specs}
    for _ in range(B):
        sampled=[]
        for _ in graphs: sampled.extend(by_graph[rng.choice(graphs)])
        gm={g:metrics(sel(sampled,**kw)) for g,kw in group_defs.items()}
        for n,(a,b,m) in specs.items():
            va,vb=gm[a][m],gm[b][m]
            if va is not None and vb is not None: samples[n].append(va-vb)
    out={}
    for n,vals in samples.items():
        vals.sort()
        if vals: out[n]={"ci95":[vals[int(.025*len(vals))],vals[int(.975*len(vals))-1]],
                         "n_boot":len(vals),"frac_le_0":sum(v<=0 for v in vals)/len(vals)}
    return out

results={}
for exp in EXPS:
    rows,keys=load(exp); groups=group_rows(rows,keys)
    results[exp]={"n_rows":len(rows),"n_graphs":len({r['graph_id'] for r in rows}),
                  "group_keys":keys,
                  "groups":{"|".join(k):metrics(v) for k,v in sorted(groups.items())},
                  "pooled":metrics(rows)}
    print(exp,len(rows),flush=True)

M=["accuracy","balanced_accuracy","auc","criterion_c","yes_rate"]
contrasts={}

def run(exp, group_defs, spec_defs):
    rows,_=load(exp)
    gm={g:metrics(sel(rows,**kw)) for g,kw in group_defs.items()}
    point={n:(gm[a][m]-gm[b][m]) for n,(a,b,m) in spec_defs.items()}
    contrasts[exp]={"point":point,"boot":boot(rows,group_defs,spec_defs)}
    print(exp,"contrasts done",flush=True)

# exp15
gd={s:{"skin":s} for s in ["vulnerability","compatibility","neutral","access"]}
sp={}
for a in ["compatibility","neutral","access"]:
    for m in M: sp[f"exp15_{a}_minus_vuln_{m}"]=(a,"vulnerability",m)
run("exp15",gd,sp)

# exp16
gd={a:{"arm":a} for a in ["VVV","CCC","CCV","VVC","VCV","CVC","CVV","VCC"]}
sp={f"exp16_CCC_minus_VVV_{m}":("CCC","VVV",m) for m in M}
run("exp16",gd,sp)

# exp17/18
for exp,ia,ib in [("exp17","enumerate","answer_only"),("exp18","structured_enum","answer_only")]:
    gd={}; sp={}
    for ins in [ia,ib]:
        for skin in ["vulnerability","compatibility","neutral"]:
            gd[f"{ins}|{skin}"]={"instruction":ins,"skin":skin}
    for skin in ["vulnerability","compatibility","neutral"]:
        for m in M: sp[f"{exp}_{ia}_minus_{ib}_{skin}_{m}"]=(f"{ia}|{skin}",f"{ib}|{skin}",m)
    for ins in [ia,ib]:
        for m in M: sp[f"{exp}_compat_minus_vuln_{ins}_{m}"]=(f"{ins}|compatibility",f"{ins}|vulnerability",m)
    run(exp,gd,sp)

# exp19
gd={}; sp={}
arms=["A0_answer_only","A1_full_scaffold","A2_sham_enum"]
for arm in arms:
    gd[arm]={"instruction":arm}
    for skin in ["vulnerability","compatibility","neutral"]:
        gd[f"{arm}|{skin}"]={"instruction":arm,"skin":skin}
for a,b in [("A1_full_scaffold","A2_sham_enum"),("A1_full_scaffold","A0_answer_only"),("A2_sham_enum","A0_answer_only")]:
    for m in M:
        sp[f"exp19_{a}_minus_{b}_pooled_{m}"]=(a,b,m)
        for skin in ["vulnerability","compatibility","neutral"]:
            sp[f"exp19_{a}_minus_{b}_{skin}_{m}"]=(f"{a}|{skin}",f"{b}|{skin}",m)
for arm in arms:
    for m in M: sp[f"exp19_compat_minus_vuln_{arm}_{m}"]=(f"{arm}|compatibility",f"{arm}|vulnerability",m)
run("exp19",gd,sp)

results["contrasts"]=contrasts
results["bootstrap"]={"B":1000,"unit":"graph_id cluster","seed":20261230}
json.dump(results,open(OUT,"w"),indent=1)
print("wrote",OUT)
