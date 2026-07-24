import numpy as np
import os

print("=== File I/O: Save & Load ===\n")

tmp = ".numpy_temp"
os.makedirs(tmp, exist_ok=True)

# Save single array (.npy)
arr = np.arange(15).reshape(3, 5)
np.save(f"{tmp}/array.npy", arr)
loaded = np.load(f"{tmp}/array.npy")
print("Original:\n", arr)
print("Loaded from .npy:\n", loaded)
print("Equal:", np.array_equal(arr, loaded))

# Save multiple arrays (.npz)
a = np.array([1, 2, 3])
b = np.array([4.0, 5.0, 6.0])
np.savez(f"{tmp}/multi.npz", x=a, y=b)
data = np.load(f"{tmp}/multi.npz")
print("\n--- NPZ (multiple arrays) ---")
print("x:", data["x"])
print("y:", data["y"])

# Save compressed
np.savez_compressed(f"{tmp}/compressed.npz", x=a, y=b)

# Save as text
np.savetxt(f"{tmp}/data.csv", arr, delimiter=",", fmt="%d")
loaded_csv = np.loadtxt(f"{tmp}/data.csv", delimiter=",", dtype=int)
print("\n--- CSV ---")
print("From CSV:\n", loaded_csv)

# Genfromtxt (handles missing data)
np.savetxt(f"{tmp}/with_header.csv", arr, delimiter=",", fmt="%d", header="a,b,c,d,e")
with_header = np.genfromtxt(f"{tmp}/with_header.csv", delimiter=",", skip_header=1)
print("\nFrom CSV with header:\n", with_header.astype(int))

# Cleanup
import shutil
shutil.rmtree(tmp)
print("\nTemp files cleaned up.")