import numpy as np

print("=== Linear Algebra ===\n")

# Matrix multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("A:\n", A)
print("B:\n", B)

# Dot product
print("\n--- Dot ---")
print("A @ B:\n", A @ B)
print("np.dot(A, B):\n", np.dot(A, B))
print("np.matmul(A, B):\n", np.matmul(A, B))

# Inner / outer
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])
print("\n--- Inner & Outer ---")
print("Inner:", np.inner(x, y))
print("Outer:\n", np.outer(x, y))

# Determinant, inverse, trace
print("\n--- Det, Inv, Trace ---")
print("det(A):", np.linalg.det(A))
print("inv(A):\n", np.linalg.inv(A))
print("trace(A):", np.trace(A))
print("A @ inv(A) (should be identity):\n", np.round(A @ np.linalg.inv(A), 2))

# Eigenvalues
print("\n--- Eigen ---")
eigvals, eigvecs = np.linalg.eig(A)
print("Eigenvalues:", eigvals)
print("Eigenvectors:\n", eigvecs)

# Solve linear systems: Ax = b
A_sys = np.array([[3, 1], [1, 2]])
b_sys = np.array([9, 8])
x_sol = np.linalg.solve(A_sys, b_sys)
print("\n--- Solve Ax = b ---")
print("Solution x:", x_sol)
print("Check A @ x:\n", A_sys @ x_sol)

# Norms
print("\n--- Norms ---")
print("L2 norm of x:", np.linalg.norm(x))
print("L1 norm of x:", np.linalg.norm(x, 1))
print("Frobenius norm of A:", np.linalg.norm(A))