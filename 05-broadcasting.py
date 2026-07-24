import numpy as np

print("=== Broadcasting Rules & Examples ===\n")

# Rule: arrays with different shapes can still operate together
# if dimensions are compatible (equal or one is 1)

# Scalar + array
a = np.arange(6).reshape(2, 3)
print("Array:\n", a)
print("Array + 10:\n", a + 10)

# (3,) + (1, 3)
row = np.array([10, 20, 30])
print("\n--- Row broadcast ---")
print("A + row:\n", a + row)

# (3, 1) + (1, 3) -> (3, 3)
col = np.array([[1], [2], [3]])
row2 = np.array([10, 20, 30])
print("\n--- Col + Row -> (3,3) ---")
print("Column:\n", col)
print("Row:", row2)
print("Result:\n", col + row2)

# (2, 3) + (2, 1)
col3 = np.array([[100], [200]])
print("\n--- A + column ---")
print("A:\n", a)
print("Column:\n", col3)
print("Result:\n", a + col3)

# Common patterns
print("\n--- Common patterns ---")
data = np.random.randn(4, 3)
mean = np.mean(data, axis=0)
print("Data:\n", np.round(data, 2))
print("Mean per column:", np.round(mean, 2))
print("Centered data:\n", np.round(data - mean, 2))

# Normalize
std = np.std(data, axis=0)
print("Std per column:", np.round(std, 2))
print("Standardized:\n", np.round((data - mean) / std, 2))