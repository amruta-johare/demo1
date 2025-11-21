# Mamdani FLC - Room Temperature -> Fan Speed (no libraries)
import numpy as np
import matplotlib.pyplot as plt

def trimf(x,a,b,c):
    return max(min((x-a)/(b-a) if b!=a else 0, (c-x)/(c-b) if c!=b else 0), 0)

# --- DEFINE FUZZY SETS (edit if asked) ---
temp_sets = {
  "COLD": (0,0,18),
  "COMF": (15,22,29),
  "HOT":  (26,35,35)
}
humid_sets = {
  "LOW": (0,0,40),
  "OK":  (30,50,70),
  "HIGH":(60,100,100)
}
fan_sets = {
  "LOW": (0,0,3),
  "MED": (2,4,6),
  "HIGH": (5,7,7)
}

# --- RULES: temp x humid -> fan
# rows: temp labels order, cols: humid labels order
rules = {
  "COLD": ["LOW","LOW","MED"],
  "COMF": ["LOW","MED","MED"],
  "HOT":  ["MED","HIGH","HIGH"]
}

# --- READ CRISP INPUT (exam: give values)
temp = float(input("Temperature (C): "))
humid = float(input("Humidity (%): "))

# --- FUZZIFY
mu_t = {k: trimf(temp,*v) for k,v in temp_sets.items()}
mu_h = {k: trimf(humid,*v) for k,v in humid_sets.items()}

# --- EVALUATE RULES (min for AND, max for OR inside rules if you use OR)
active = []
h_labels = list(humid_sets.keys())
for ti, row in rules.items():
    for j, hi in enumerate(h_labels):
        out = row[j]
        strength = min(mu_t[ti], mu_h[hi])
        if strength>0:
            active.append((out,strength))

# --- AGGREGATE and DEFUZZIFY via centroid on output universe
x = np.linspace(0,7,400)
agg = np.zeros_like(x)
for term, s in active:
    a,b,c = fan_sets[term]
    mf = np.array([min(trimf(xx,a,b,c), s) for xx in x])
    agg = np.maximum(agg, mf)
crisp = np.sum(x*agg)/np.sum(agg) if np.sum(agg)>0 else 0
print(f"Recommended fan level (crisp): {crisp:.2f}")

# Optional plot (output)
plt.plot(x, agg); plt.title("Aggregated output"); plt.xlabel("Fan speed"); plt.show()

########################
def fuzzify_temp(t):
    cold = max(0, min(1, (25 - t) / 10))
    warm = max(0, 1 - abs(t - 25) / 5)
    hot  = max(0, min(1, (t - 25) / 10))
    return cold, warm, hot

def rule_base(cold, warm, hot):
    low  = cold
    med  = warm
    high = hot
    return low, med, high

def defuzzify(low, med, high):
    num = low*20 + med*50 + high*80
    den = low + med + high
    return num/den if den!=0 else 0

t = float(input("Enter Room Temp: "))
cold, warm, hot = fuzzify_temp(t)
low, med, high = rule_base(cold, warm, hot)
output = defuzzify(low, med, high)
print("Fan Speed =", output)

