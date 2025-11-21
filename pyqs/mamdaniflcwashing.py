# Minimal Mamdani washing machine (load,dirt -> time) - pure Python
import numpy as np

def trimf(x,a,b,c): return max(min((x-a)/(b-a) if b!=a else 0, (c-x)/(c-b) if c!=b else 0),0)
# sets
load = {"low":(0,0,5),"med":(3,5,7),"high":(6,10,10)}
dirt = {"low":(0,0,4),"med":(3,5,7),"high":(6,10,10)}
time = {"short":(0,0,20),"normal":(15,30,45),"long":(40,60,60)}
# rules (simple)
rules = [
  (lambda L,D: min(L["low"],D["low"]), "short"),
  (lambda L,D: max(L["med"],D["med"]), "normal"),
  (lambda L,D: max(L["high"],D["high"]), "long"),
]
def compute(load_val,dirt_val):
    L = {k:trimf(load_val,*v) for k,v in load.items()}
    D = {k:trimf(dirt_val,*v) for k,v in dirt.items()}
    active=[]
    for cond,label in rules:
        strength = cond(L,D)
        if strength>0: active.append((label,strength))
    # aggregate & centroid
    x = np.linspace(0,60,400); agg=np.zeros_like(x)
    for lab,s in active:
        a,b,c = time[lab]
        mf = np.array([min(trimf(xx,a,b,c),s) for xx in x])
        agg = np.maximum(agg,mf)
    return np.sum(x*agg)/np.sum(agg) if np.sum(agg)>0 else 0

print("Wash time:", compute(7,6))
