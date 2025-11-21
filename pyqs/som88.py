# Kohonen SOM for 8x8 binary images (no libs)
import numpy as np

# --- PARAMETERS
map_r, map_c = 4, 4     # small map (you can use 8x8 map)
epochs = 200
lr0 = 0.5

# Example: create simple patterns (8x8 flattened). Replace with exam patterns.
# Here: two example patterns (A-like / B-like) — replace with real 8x8 arrays
p1 = np.random.choice([1,-1], size=(64,))
p2 = np.roll(p1, 5)
patterns = np.vstack([p1,p2])

# Initialize weights: map_r x map_c x dim
w = np.random.randn(map_r, map_c, patterns.shape[1])

def train_som(w, patterns):
    tmax = epochs
    for t in range(tmax):
        lr = lr0*(1 - t/tmax)
        sigma = max(map_r,map_c)/2 * (1 - t/tmax)
        for x in patterns:
            # winner
            d = np.linalg.norm(w - x, axis=2)
            r,c = np.unravel_index(np.argmin(d), (map_r,map_c))
            # neighborhood update (Gaussian)
            for i in range(map_r):
                for j in range(map_c):
                    dist_sq = (i-r)**2 + (j-c)**2
                    h = np.exp(-dist_sq/(2*(sigma**2))) if sigma>0 else (1 if (i,j)==(r,c) else 0)
                    w[i,j] += lr*h*(x - w[i,j])
    return w

w = train_som(w, patterns)
print("Trained SOM weights shape:", w.shape)
# To classify a pattern: find BMU
def classify(x):
    d = np.linalg.norm(w - x, axis=2)
    return np.unravel_index(np.argmin(d),(map_r,map_c))
print("Pattern1 BMU:", classify(patterns[0]))
