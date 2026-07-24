import numpy as np

print("=== Indexing, Slicing & Boolean Indexing ===\n")

arr = np.arange(12).reshape(3, 4)
print("Array (3,4):\n", arr)

# Basic indexing
print("\n--- Basic Indexing ---")
print("arr[1, 2]:", arr[1, 2])
print("arr[0]:", arr[0])
print("arr[-1]:", arr[-1])

# Slicing
print("\n--- Slicing ---")
print("arr[:, 1:3]:\n", arr[:, 1:3])
print("arr[1:, :2]:\n", arr[1:, :2])
print("arr[::2, ::2]:\n", arr[::2, ::2])

# Fancy indexing (integer arrays)
print("\n--- Fancy Indexing ---")
rows = np.array([0, 2])
cols = np.array([1, 3])
print("Indices (0,1) & (2,3):", arr[rows, cols])
print("Rows 0 and 2:\n", arr[[0, 2]])
print("Specific corners:\n", arr[[0, 2]][:, [0, -1]])

# Boolean indexing
print("\n--- Boolean Indexing ---")
cond = arr > 5
print("Condition (>5):\n", cond)
print("Values > 5:", arr[cond])

arr2d = np.random.randn(4, 4)
print("\nRandom normal:\n", np.round(arr2d, 2))
print("Positive values:", np.round(arr2d[arr2d > 0], 2))

# where()
print("\n--- np.where() ---")
print("Where even:\n", np.where(arr % 2 == 0, "even", "odd"))