import numpy as np
import matplotlib.pyplot as plt

# =============================
# UNIVERSAL TRIANGULAR MF
# =============================
def trimf(x, a, b, c):
    if x <= a or x >= c:
        return 0
    elif a <= x <= b:
        return (x - a) / (b - a)
    elif b <= x <= c:
        return (c - x) / (c - b)
    return 0

# =============================
# 1. DEFINE FUZZY SETS (EDIT THESE ONLY)
# =============================

# Example: INPUT 1 (Temperature)
input1_sets = {
    "LOW":  (0, 0, 20),
    "MED":  (10, 25, 40),
    "HIGH": (30, 50, 50)
}

# Example: INPUT 2 (Humidity)
input2_sets = {
    "DRY":    (0, 0, 40),
    "NORMAL": (30, 50, 70),
    "WET":    (60, 100, 100)
}

# Example: OUTPUT (Fan Speed)
output_sets = {
    "SLOW":  (0, 0, 50),
    "MED":   (30, 50, 70),
    "FAST":  (60, 100, 100)
}

# RULE TABLE (Input1 × Input2)
#          DRY     NORMAL    WET
rules = {
    "LOW":  ["SLOW", "SLOW", "MED"],
    "MED":  ["SLOW", "MED",  "FAST"],
    "HIGH": ["MED",  "FAST", "FAST"]
}

# =============================
# 2. GET USER INPUTS
# =============================
x_val = float(input("Enter Input 1 value: "))
y_val = float(input("Enter Input 2 value: "))

# =============================
# 3. COMPUTE MEMBERSHIP VALUES
# =============================
mu_x = {name: trimf(x_val, *params) for name, params in input1_sets.items()}
mu_y = {name: trimf(y_val, *params) for name, params in input2_sets.items()}

print("\nInput 1 MF values:")
for k, v in mu_x.items():
    print(f"{k}: {v:.3f}")

print("\nInput 2 MF values:")
for k, v in mu_y.items():
    print(f"{k}: {v:.3f}")

# =============================
# 4. APPLY RULES USING min()
# =============================
active_rules = []
labels_y = list(input2_sets.keys())

print("\nRule Evaluation:")
for x_label, row in rules.items():
    for j, y_label in enumerate(labels_y):
        out_label = row[j]
        strength = min(mu_x[x_label], mu_y[y_label])
        if strength > 0:
            active_rules.append((x_label, y_label, out_label, strength))
            print(f"IF {x_label} AND {y_label} → {out_label} (µ={strength:.3f})")

# =============================
# 5. DEFUZZIFICATION (Truncated Triangle Centroid)
# =============================
best_rule = max(active_rules, key=lambda x: x[3])
out_name = best_rule[2]
mu_value = best_rule[3]

a, b, c = output_sets[out_name]

z1 = a + mu_value * (b - a)
z2 = c - mu_value * (c - b)
crisp_output = (z1 + z2) / 2

print(f"\nDominant Rule → Output = {out_name}, µ={mu_value:.3f}")
print(f"Crisp Output = {crisp_output:.2f}")

# =============================
# 6. OUTPUT MF PLOT
# =============================
x = np.linspace(min(a for a,b,c in output_sets.values()),
                max(c for a,b,c in output_sets.values()), 400)

plt.figure(figsize=(8,4))
for name, (a, b, c) in output_sets.items():
    y = [trimf(v, a, b, c) for v in x]
    if name == out_name:
        y_cut = np.minimum(y, mu_value)
        plt.fill_between(x, 0, y_cut, alpha=0.4)
    plt.plot(x, y, label=name)

plt.axvline(crisp_output, color='r', linestyle='--', label=f"Output={crisp_output:.1f}")
plt.title("Output Fuzzy Set (Defuzzification)")
plt.legend()
plt.grid(True)
plt.show()
