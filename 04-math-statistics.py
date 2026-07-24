import numpy as np

print("=== Math, Statistics & Aggregations ===\n")

a = np.array([[1, 2, 3], [4, 5, 6]], dtype=float)
b = np.array([[7, 8, 9], [10, 11, 12]], dtype=float)

print("Array A:\n", a)
print("Array B:\n", b)

# Element-wise operations
print("\n--- Element-wise ---")
print("A + B:\n", a + b)
print("A * B:\n", a * b)
print("A ** 2:\n", a ** 2)
print("1 / A:\n", 1 / a)

# Universal functions (ufuncs)
print("\n--- Ufuncs ---")
print("sqrt:\n", np.sqrt(a))
print("exp:\n", np.exp(a))
print("sin:\n", np.sin(a))
print("log:\n", np.log(a + 1))
print("power(2):\n", np.power(a, 2))

# Aggregations
print("\n--- Aggregations ---")
print("Sum:", np.sum(a))
print("Mean:", np.mean(a))
print("Std:", np.std(a))
print("Var:", np.var(a))
print("Min:", np.min(a), "at", np.argmin(a))
print("Max:", np.max(a), "at", np.argmax(a))
print("Median:", np.median(a))

# Along axes
print("\n--- Axis-wise ---")
print("Sum axis=0 (cols):", np.sum(a, axis=0))
print("Sum axis=1 (rows):", np.sum(a, axis=1))
print("Cumsum:", np.cumsum(a))
print("Cumsum axis=0:\n", np.cumsum(a, axis=0))

# Nan-safe ops
arr_nan = np.array([1, 2, np.nan, 4])
print("\n--- NaN-safe ---")
print("With NaN:", np.nanmean(arr_nan), np.nansum(arr_nan))