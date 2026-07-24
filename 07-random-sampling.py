import numpy as np

print("=== Random Number Generation ===\n")

rng = np.random.default_rng(42)

# Uniform
uniform = rng.uniform(0, 1, (3, 4))
print("Uniform (0,1) 3x4:\n", np.round(uniform, 3))

# Normal / standard normal
normal = rng.normal(0, 1, 1000)
print("\nNormal (mean=0, std=1):")
print(f"  Mean: {np.mean(normal):.3f}, Std: {np.std(normal):.3f}")

# Integers
ints = rng.integers(1, 100, 10)
print("\nRandom integers 1-99:\n", ints)

# Shuffle
arr = np.arange(10)
rng.shuffle(arr)
print("\nShuffled:", arr)

# Choice
colors = ["red", "blue", "green", "yellow"]
chosen = rng.choice(colors, size=5, replace=True)
print("Random choices (with replacement):", chosen)
chosen2 = rng.choice(colors, size=2, replace=False)
print("Random choices (no replacement):", chosen2)

# Seeds and reproducibility
print("\n--- Seeding ---")
rng1 = np.random.default_rng(123)
rng2 = np.random.default_rng(123)
print("Same seed -> same values:", np.array_equal(rng1.random(3), rng2.random(3)))

# Common distributions
print("\n--- Distributions ---")
sample_beta = rng.beta(2, 5, 5)
sample_binom = rng.binomial(10, 0.5, 5)
sample_expo = rng.exponential(1.0, 5)
sample_poisson = rng.poisson(3, 5)
print("Beta(2,5):", np.round(sample_beta, 3))
print("Binomial(10,0.5):", sample_binom)
print("Exponential(1):", np.round(sample_expo, 3))
print("Poisson(3):", sample_poisson)