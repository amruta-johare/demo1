# Step 1: Define inputs and outputs

# Input variables and their fuzzy sets
inputs = {
    "Temperature (T)": {"Cold", "Comfort", "Hot"},
    "Humidity (H)": {"Dry", "Normal", "Humid"}
}

# Output variable and its fuzzy sets
outputs = {
    "Fan_Speed (S)": {"OFF", "LOW", "MEDIUM", "HIGH", "MAX"}
}
print("Inputs:")
for var, sets in inputs.items():
    print(f"  {var}: {sets}")

print("\nOutput:")
for var, sets in outputs.items():
    print(f"  {var}: {sets}")


# Step 2: Fuzzification


# Input 1: Temperature (°C)
# Universe: [15, 40]
# Triangular MFs:
# Cold(15,18,22), Comfort(20,24,28), Hot(26,30,40)

def mu_Cold(T):
    if T <= 15:
        return 0
    elif 15 < T <= 18:
        return (T - 15) / (18 - 15)
    elif 18 < T <= 22:
        return (22 - T) / (22 - 18)
    else:
        return 0

def mu_Comfort(T):
    if T <= 20:
        return 0
    elif 20 < T <= 24:
        return (T - 20) / (24 - 20)
    elif 24 < T <= 28:
        return (28 - T) / (28 - 24)
    else:
        return 0

def mu_Hot(T):
    if T <= 26:
        return 0
    elif 26 < T <= 30:
        return (T - 26) / (30 - 26)
    elif 30 < T <= 40:
        return (40 - T) / (40 - 30)
    else:
        return 0



# Input 2: Humidity (%RH)
# Universe: [10, 100]
# Triangular MFs:
# Dry(10,25,40), Normal(30,50,70), Humid(60,75,100)
def mu_Dry(H):
    if H <= 10:
        return 0
    elif 10 < H <= 25:
        return (H - 10) / (25 - 10)
    elif 25 < H <= 40:
        return (40 - H) / (40 - 25)
    else:
        return 0

def mu_Normal(H):
    if H <= 30:
        return 0
    elif 30 < H <= 50:
        return (H - 30) / (50 - 30)
    elif 50 < H <= 70:
        return (70 - H) / (70 - 50)
    else:
        return 0

def mu_Humid(H):
    if H <= 60:
        return 0
    elif 60 < H <= 75:
        return (H - 60) / (75 - 60)
    elif 75 < H <= 100:
        return (100 - H) / (100 - 75)
    else:
        return 0



# Output: Fan Speed (%)
# Universe: [0, 100]
# Triangular MFs:
# OFF(0,5,15), LOW(10,25,40), MEDIUM(35,50,65),
# HIGH(60,75,90), MAX(85,95,100)
def mu_OFF(S):
    if S <= 0 or S >= 15:
        return 0
    elif 0 < S < 5:
        return (S - 0) / (5 - 0)
    elif 5 <= S < 15:
        return (15 - S) / (15 - 5)
    else:
        return 0

def mu_LOW(S):
    if S <= 10 or S >= 40:
        return 0
    elif 10 < S < 25:
        return (S - 10) / (25 - 10)
    elif 25 <= S < 40:
        return (40 - S) / (40 - 25)
    else:
        return 0

def mu_MEDIUM(S):
    if S <= 35 or S >= 65:
        return 0
    elif 35 < S < 50:
        return (S - 35) / (50 - 35)
    elif 50 <= S < 65:
        return (65 - S) / (65 - 50)
    else:
        return 0

def mu_HIGH(S):
    if S <= 60 or S >= 90:
        return 0
    elif 60 < S < 75:
        return (S - 60) / (75 - 60)
    elif 75 <= S < 90:
        return (90 - S) / (90 - 75)
    else:
        return 0

def mu_MAX(S):
    if S <= 85 or S >= 100:
        return 0
    elif 85 < S < 95:
        return (S - 85) / (95 - 85)
    elif 95 <= S < 100:
        return (100 - S) / (100 - 95)
    else:
        return 0


def print_membership_formula(var_name, fuzzy_set, ranges):
    print(f"μ_{fuzzy_set}({var_name}) =")
    for formula, condition in ranges:
        print(f"    {formula} , {condition}")
    print()

# Temperature (°C) — [15, 40]

ranges_Cold = [
    ("0", "T <= 15 or T >= 22"),
    ("(T - 15)/(18 - 15)", "15 < T < 18"),
    ("(22 - T)/(22 - 18)", "18 <= T < 22")
]

ranges_Comfort = [
    ("0", "T <= 20 or T >= 28"),
    ("(T - 20)/(24 - 20)", "20 < T < 24"),
    ("(28 - T)/(28 - 24)", "24 <= T < 28")
]

ranges_Hot = [
    ("0", "T <= 26"),
    ("(T - 26)/(30 - 26)", "26 < T < 30"),
    ("(40 - T)/(40 - 30)", "30 <= T < 40")
]

# Humidity (%RH) — [10, 100]

ranges_Dry = [
    ("0", "H <= 10 or H >= 40"),
    ("(H - 10)/(25 - 10)", "10 < H < 25"),
    ("(40 - H)/(40 - 25)", "25 <= H < 40")
]

ranges_Normal = [
    ("0", "H <= 30 or H >= 70"),
    ("(H - 30)/(50 - 30)", "30 < H < 50"),
    ("(70 - H)/(70 - 50)", "50 <= H < 70")
]

ranges_Humid = [
    ("0", "H <= 60 or H >= 100"),
    ("(H - 60)/(75 - 60)", "60 < H < 75"),
    ("(100 - H)/(100 - 75)", "75 <= H < 100")
]

# Fan Speed (%) — [0, 100]

ranges_OFF = [
    ("0", "S <= 0 or S >= 15"),
    ("(S - 0)/(5 - 0)", "0 < S < 5"),
    ("(15 - S)/(15 - 5)", "5 <= S < 15")
]

ranges_LOW = [
    ("0", "S <= 10 or S >= 40"),
    ("(S - 10)/(25 - 10)", "10 < S < 25"),
    ("(40 - S)/(40 - 25)", "25 <= S < 40")
]

ranges_MEDIUM = [
    ("0", "S <= 35 or S >= 65"),
    ("(S - 35)/(50 - 35)", "35 < S < 50"),
    ("(65 - S)/(65 - 50)", "50 <= S < 65")
]

ranges_HIGH = [
    ("0", "S <= 60 or S >= 90"),
    ("(S - 60)/(75 - 60)", "60 < S < 75"),
    ("(90 - S)/(90 - 75)", "75 <= S < 90")
]

ranges_MAX = [
    ("0", "S <= 85 or S >= 100"),
    ("(S - 85)/(95 - 85)", "85 < S < 95"),
    ("(100 - S)/(100 - 95)", "95 <= S < 100")
]


print("Input 1: Temperature (T)")
print_membership_formula("T", "Cold", ranges_Cold)
print_membership_formula("T", "Comfort", ranges_Comfort)
print_membership_formula("T", "Hot", ranges_Hot)

print("Input 2: Humidity (H)")
print_membership_formula("H", "Dry", ranges_Dry)
print_membership_formula("H", "Normal", ranges_Normal)
print_membership_formula("H", "Humid", ranges_Humid)

print("Output: Fan Speed (S)")
print_membership_formula("S", "OFF", ranges_OFF)
print_membership_formula("S", "LOW", ranges_LOW)
print_membership_formula("S", "MEDIUM", ranges_MEDIUM)
print_membership_formula("S", "HIGH", ranges_HIGH)
print_membership_formula("S", "MAX", ranges_MAX)
import pandas as pd

def mu_triangular(x, a, b, c):
    if x <= a or x >= c:
        return 0
    elif a < x <= b:
        return (x - a) / (b - a)
    elif b < x < c:
        return (c - x) / (c - b)
    else:
        return 0

# Temperature
def mu_Cold(T): return mu_triangular(T, 15, 18, 22)
def mu_Comfort(T): return mu_triangular(T, 22, 26, 30)
def mu_Hot(T): return mu_triangular(T, 28, 34, 40)

# Humidity
def mu_Dry(H): return mu_triangular(H, 10, 25, 40)
def mu_Normal(H): return mu_triangular(H, 40, 55, 70)
def mu_Humid(H): return mu_triangular(H, 60, 80, 100)
import numpy as np
import matplotlib.pyplot as plt

T_range = np.linspace(15, 40, 500)   # Temperature (°C)
H_range = np.linspace(10, 100, 500)  # Humidity (%RH)
S_range = np.linspace(0, 100, 500)   # Fan Speed (%)

def mu_Cold(T):
    return np.piecewise(T,
        [T<=15, (T>15)&(T<18), (T>=18)&(T<22), T>=22],
        [0, lambda T:(T-15)/(18-15), lambda T:(22-T)/(22-18), 0])

def mu_Comfort(T):
    return np.piecewise(T,
        [T<=20, (T>20)&(T<24), (T>=24)&(T<28), T>=28],
        [0, lambda T:(T-20)/(24-20), lambda T:(28-T)/(28-24), 0])

def mu_Hot(T):
    return np.piecewise(T,
        [T<=26, (T>26)&(T<30), (T>=30)&(T<40), T>=40],
        [0, lambda T:(T-26)/(30-26), lambda T:(40-T)/(40-30), 0])

def mu_Dry(H):
    return np.piecewise(H,
        [H<=10, (H>10)&(H<25), (H>=25)&(H<40), H>=40],
        [0, lambda H:(H-10)/(25-10), lambda H:(40-H)/(40-25), 0])

def mu_Normal(H):
    return np.piecewise(H,
        [H<=30, (H>30)&(H<50), (H>=50)&(H<70), H>=70],
        [0, lambda H:(H-30)/(50-30), lambda H:(70-H)/(70-50), 0])

def mu_Humid(H):
    return np.piecewise(H,
        [H<=60, (H>60)&(H<75), (H>=75)&(H<100), H>=100],
        [0, lambda H:(H-60)/(75-60), lambda H:(100-H)/(100-75), 0])

def mu_OFF(S):
    return np.piecewise(S,
        [S<=0, (S>0)&(S<5), (S>=5)&(S<15), S>=15],
        [0, lambda S:(S-0)/(5-0), lambda S:(15-S)/(15-5), 0])

def mu_LOW(S):
    return np.piecewise(S,
        [S<=10, (S>10)&(S<25), (S>=25)&(S<40), S>=40],
        [0, lambda S:(S-10)/(25-10), lambda S:(40-S)/(40-25), 0])

def mu_MEDIUM(S):
    return np.piecewise(S,
        [S<=35, (S>35)&(S<50), (S>=50)&(S<65), S>=65],
        [0, lambda S:(S-35)/(50-35), lambda S:(65-S)/(65-50), 0])

def mu_HIGH(S):
    return np.piecewise(S,
        [S<=60, (S>60)&(S<75), (S>=75)&(S<90), S>=90],
        [0, lambda S:(S-60)/(75-60), lambda S:(90-S)/(90-75), 0])

def mu_MAX(S):
    return np.piecewise(S,
        [S<=85, (S>85)&(S<95), (S>=95)&(S<100), S>=100],
        [0, lambda S:(S-85)/(95-85), lambda S:(100-S)/(100-95), 0])

plt.figure(figsize=(8,5))
plt.plot(T_range, mu_Cold(T_range), label='Cold')
plt.plot(T_range, mu_Comfort(T_range), label='Comfort')
plt.plot(T_range, mu_Hot(T_range), label='Hot')
plt.title("Membership Functions for Temperature (°C)")
plt.xlabel("Temperature (°C)")
plt.ylabel("Membership Degree μ(T)")
plt.legend()
plt.grid(True)
plt.show()

plt.figure(figsize=(8,5))
plt.plot(H_range, mu_Dry(H_range), label='Dry')
plt.plot(H_range, mu_Normal(H_range), label='Normal')
plt.plot(H_range, mu_Humid(H_range), label='Humid')
plt.title("Membership Functions for Humidity (%RH)")
plt.xlabel("Humidity (%RH)")
plt.ylabel("Membership Degree μ(H)")
plt.legend()
plt.grid(True)
plt.show()

# -----------------------------
# Plot Fan Speed Memberships
# -----------------------------
plt.figure(figsize=(8,5))
plt.plot(S_range, mu_OFF(S_range), label='OFF')
plt.plot(S_range, mu_LOW(S_range), label='LOW')
plt.plot(S_range, mu_MEDIUM(S_range), label='MEDIUM')
plt.plot(S_range, mu_HIGH(S_range), label='HIGH')
plt.plot(S_range, mu_MAX(S_range), label='MAX')
plt.title("Membership Functions for Fan Speed (%)")
plt.xlabel("Fan Speed (%)")
plt.ylabel("Membership Degree μ(S)")
plt.legend()
plt.grid(True)
plt.show()
rules = {
    "Dry": {"Cold": "LOW", "Comfort": "MEDIUM", "Hot": "HIGH"},
    "Normal": {"Cold": "MEDIUM", "Comfort": "HIGH", "Hot": "MAX"},
    "Humid": {"Cold": "HIGH", "Comfort": "MAX", "Hot": "MAX"}
}

rule_df = pd.DataFrame(rules).T
print("Fuzzy Rule Base (Fan Speed Command):")
print(rule_df, "\n")
# Example
T_in = 29   # °C
H_in = 65   # %RH

# Compute membership degrees
mu_T = {"Cold": mu_Cold(T_in), "Comfort": mu_Comfort(T_in), "Hot": mu_Hot(T_in)}
mu_H = {"Dry": mu_Dry(H_in), "Normal": mu_Normal(H_in), "Humid": mu_Humid(H_in)}

print("Temperature memberships:", mu_T)
print("Humidity memberships:", mu_H, "\n")

# Build rule evaluation matrix
eval_matrix = pd.DataFrame(index=["Dry", "Normal", "Humid"], columns=["Cold", "Comfort", "Hot"], data=0.0)

for h in ["Dry", "Normal", "Humid"]:
    for t in ["Cold", "Comfort", "Hot"]:
        eval_matrix.loc[h, t] = min(mu_H[h], mu_T[t])

print("Rule Evaluation Matrix (Firing Strengths):")
print(eval_matrix.round(3))
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Output fuzzy sets

output_values = {
    "LOW": 0.2,
    "MEDIUM": 0.4,
    "HIGH": 0.7,
    "MAX": 1.0
}

def mu_LOW(x):
    return np.piecewise(x, [x <= 0.2, (x > 0.2) & (x < 0.4), x >= 0.4],
                        [1, lambda x: (0.4 - x) / 0.2, 0])

def mu_MEDIUM(x):
    return np.piecewise(x, [x <= 0.2, (x > 0.2) & (x < 0.4),
                            (x >= 0.4) & (x < 0.6), x >= 0.6],
                        [0, lambda x: (x - 0.2) / 0.2,
                         lambda x: (0.6 - x) / 0.2, 0])

def mu_HIGH(x):
    return np.piecewise(x, [x <= 0.4, (x > 0.4) & (x < 0.7), x >= 0.7],
                        [0, lambda x: (x - 0.4) / 0.3, 1])

def mu_MAX(x):
    return np.piecewise(x, [x <= 0.7, (x > 0.7) & (x < 1.0), x >= 1.0],
                        [0, lambda x: (x - 0.7) / 0.3, 1])

rules = {
    "Dry": {"Cold": "LOW", "Comfort": "MEDIUM", "Hot": "HIGH"},
    "Normal": {"Cold": "MEDIUM", "Comfort": "HIGH", "Hot": "MAX"},
    "Humid": {"Cold": "HIGH", "Comfort": "MAX", "Hot": "MAX"}
}

eval_matrix = pd.DataFrame({
    "Cold": [0.0, 0.0, 0.0],
    "Comfort": [0.0, 0.25, 0.25],
    "Hot": [0.0, 0.167, 0.167]
}, index=["Dry", "Normal", "Humid"])

# Defuzzification
weighted_outputs = []

for h in ["Dry", "Normal", "Humid"]:
    for t in ["Cold", "Comfort", "Hot"]:
        fs = eval_matrix.loc[h, t]
        if fs > 0:
            out_set = rules[h][t]
            weighted_outputs.append((out_set, fs))

num = sum(fs * output_values[out] for out, fs in weighted_outputs)
den = sum(fs for _, fs in weighted_outputs)
FanSpeed_crisp = num / den if den != 0 else 0

print("Crisp Fan Speed Output:", round(FanSpeed_crisp, 3))

x = np.linspace(0, 1, 500)
plt.figure(figsize=(8,5))
plt.plot(x, mu_LOW(x), label='LOW')
plt.plot(x, mu_MEDIUM(x), label='MEDIUM')
plt.plot(x, mu_HIGH(x), label='HIGH')
plt.plot(x, mu_MAX(x), label='MAX')

plt.axvline(FanSpeed_crisp, color='red', linestyle='--',
            label=f'Crisp Output = {FanSpeed_crisp:.3f}')

plt.title("Defuzzification of Fan Speed")
plt.xlabel("Fan Speed (Normalized)")
plt.ylabel("Membership Degree μ")
plt.legend()
plt.grid(True)
plt.show()
