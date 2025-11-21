# Mamdani FLC for Washing Machine (NO INBUILT LIBRARY)

import numpy as np

# ------------------------
# 1. Membership Functions
# ------------------------

def trimf(x, a, b, c):
    """Triangular membership function"""
    return max(min((x-a)/(b-a), (c-x)/(c-b)), 0)

# Dirtiness
def dirt_low(x): return trimf(x, 0, 0, 5)
def dirt_med(x): return trimf(x, 2, 5, 8)
def dirt_high(x): return trimf(x, 5, 10, 10)

# Grease
def grease_low(x): return trimf(x, 0, 0, 5)
def grease_med(x): return trimf(x, 2, 5, 8)
def grease_high(x): return trimf(x, 5, 10, 10)

# Wash Time
def wt_short(x): return trimf(x, 0, 0, 30)
def wt_med(x): return trimf(x, 15, 30, 45)
def wt_long(x): return trimf(x, 30, 60, 60)

# ------------------------
# 2. Fuzzification
# ------------------------

def fuzzify(dirt, grease):
    return {
        "dirt": {
            "low": dirt_low(dirt),
            "med": dirt_med(dirt),
            "high": dirt_high(dirt)
        },
        "grease": {
            "low": grease_low(grease),
            "med": grease_med(grease),
            "high": grease_high(grease)
        }
    }

# ------------------------
# 3. Rule Evaluation (Mamdani)
# ------------------------

def apply_rules(F):
    rules = []

    # Rule 1: If dirt low AND grease low -> short
    r1 = min(F["dirt"]["low"], F["grease"]["low"])
    rules.append(("short", r1))

    # Rule 2: If dirt med OR grease med -> medium
    r2 = max(F["dirt"]["med"], F["grease"]["med"])
    rules.append(("medium", r2))

    # Rule 3: If dirt high OR grease high -> long
    r3 = max(F["dirt"]["high"], F["grease"]["high"])
    rules.append(("long", r3))

    # Rule 4: If dirt high AND grease high -> long
    r4 = min(F["dirt"]["high"], F["grease"]["high"])
    rules.append(("long", r4))

    return rules

# ------------------------
# 4. Aggregation + Defuzzification (Centroid)
# ------------------------

def defuzzify(rules):
    x = np.linspace(0, 60, 300)
    agg = np.zeros_like(x)

    for (term, strength) in rules:
        if term == "short":
            mf = np.array([min(wt_short(i), strength) for i in x])
        elif term == "medium":
            mf = np.array([min(wt_med(i), strength) for i in x])
        elif term == "long":
            mf = np.array([min(wt_long(i), strength) for i in x])

        agg = np.maximum(agg, mf)

    # Centroid
    return np.sum(x * agg) / np.sum(agg)

# ------------------------
# MAIN FUNCTION
# ------------------------

def mamdani_washing_machine(dirt, grease):
    F = fuzzify(dirt, grease)
    rules = apply_rules(F)
    wash_time = defuzzify(rules)
    return wash_time

# Example
dirtiness = 7
grease = 6
result = mamdani_washing_machine(dirtiness, grease)
print("Recommended Wash Time:", round(result, 2), "minutes")
