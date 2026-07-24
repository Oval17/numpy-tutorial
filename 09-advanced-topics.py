import numpy as np

print("=== Advanced Topics: Views, Copies, Structured Arrays, Vectorize ===\n")

# Views vs copies
arr = np.arange(12).reshape(3, 4)
view = arr[:2, :2]
copy = arr[:2, :2].copy()

print("Original:\n", arr)
view[0, 0] = 999
print("\nAfter modifying view[0,0] = 999:")
print("View:\n", view)
print("Original also changed:\n", arr)

arr[0, 0] = 0
print("\nAfter resetting:")
print("Array:\n", arr)
print("View still sees 999:\n", view)

# Structured arrays
print("\n--- Structured Arrays ---")
dtype = [("name", "U10"), ("age", "i4"), ("score", "f8")]
data = np.array([
    ("Alice", 25, 92.5),
    ("Bob", 30, 88.0),
    ("Charlie", 22, 95.3)
], dtype=dtype)
print("Names:", data["name"])
print("Ages:", data["age"])
print("Mean score:", np.mean(data["score"]))
print("Filter > 90:", data[data["score"] > 90]["name"])

# vectorize (applying function element-wise)
def f(x, y):
    return 2 * x + y ** 2

vfunc = np.vectorize(f)
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])
print("\n--- vectorize ---")
print("f(x, y):", vfunc(x, y))

# meshgrid
xs = np.linspace(-2, 2, 3)
ys = np.linspace(-2, 2, 3)
X, Y = np.meshgrid(xs, ys)
print("\n--- Meshgrid ---")
print("X:\n", X)
print("Y:\n", Y)
print("Z = sqrt(X^2 + Y^2):\n", np.round(np.sqrt(X**2 + Y**2), 2))

# Unique
arr = np.array([1, 2, 2, 3, 3, 3, 4])
print("\n--- Unique ---")
print("Values:", np.unique(arr))
print("Counts:", np.unique(arr, return_counts=True)[1])