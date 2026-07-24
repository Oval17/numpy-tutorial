import numpy as np

print("=== NumPy Basics: Arrays & Attributes ===\n")

# Creating arrays
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.zeros((3, 3))
arr3 = np.ones((2, 4))
arr4 = np.full((2, 2), 7)
arr5 = np.eye(3)
arr6 = np.arange(0, 10, 2)
arr7 = np.linspace(0, 1, 5)

print("From list:", arr1)
print("Zeros:\n", arr2)
print("Ones:\n", arr3)
print("Full (7s):\n", arr4)
print("Identity:\n", arr5)
print("Arange 0-10 step 2:", arr6)
print("Linspace 0-1 (5 pts):", arr7)

# Array attributes
print("\n--- Attributes ---")
print("Shape:", arr1.shape)
print("Dimensions:", arr1.ndim)
print("Size:", arr1.size)
print("Dtype:", arr1.dtype)
print("Item size (bytes):", arr1.itemsize)

# Reshape
a = np.arange(12)
print("\nOriginal:", a)
print("Reshaped (3,4):\n", a.reshape(3, 4))
print("Reshaped (2,2,3):\n", a.reshape(2, 2, 3))