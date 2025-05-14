import numpy as np

arr1 = np.array(([1, 2], [3, 4]))
arr2 = np.array(([5, 6], [7, 8]))

linier_multiply = np.dot(arr1, arr2)

a1_transpose = arr1.T

A = np.array([[4, 7], [2, 6]])

inverse_A = np.linalg.inv(A)

print("Original A:\n", A)
print("Inverse of A:\n", inverse_A)