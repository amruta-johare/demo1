# Define fuzzy sets as Python dictionaries
A = {"low": 0.2, "medium": 0.6, "high": 0.9}
B = {"low": 0.5, "medium": 0.3, "high": 0.7}

# Fuzzy operations
def fuzzy_union(A, B):
    return {x: max(A[x], B[x]) for x in A}

def fuzzy_intersection(A, B):
    return {x: min(A[x], B[x]) for x in A}

def fuzzy_complement(A):
    return {x: 1 - A[x] for x in A}

print("Union:", fuzzy_union(A, B))
print("Intersection:", fuzzy_intersection(A, B))
print("Complement A:", fuzzy_complement(A))

A = {"cold": 1.0, "warm": 0.5, "hot": 0.1}

import numpy as np

# Fuzzy sets
X = {"young": 0.8, "adult": 0.4}
Y = {"short": 0.7, "tall": 0.3}

# Build fuzzy relation R (X × Y)
R = {}

for x in X:
    R[x] = {}
    for y in Y:
        R[x][y] = min(X[x], Y[y])

print("Fuzzy Relation R:")
for x in R:
    print(x, R[x])

import numpy as np

# Example relations
R1 = {
    "x1": {"y1": 0.6, "y2": 0.8},
    "x2": {"y1": 0.3, "y2": 0.9}
}

R2 = {
    "y1": {"z1": 0.4, "z2": 0.7},
    "y2": {"z1": 0.6, "z2": 0.5}
}

# Composition R = R1 ○ R2
R = {}

for x in R1:
    R[x] = {}
    for z in ["z1", "z2"]:
        values = []
        for y in R1[x]:
            values.append(min(R1[x][y], R2[y][z]))
        R[x][z] = max(values)

print("Composition:")
print(R)
