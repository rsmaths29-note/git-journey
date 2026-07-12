import numpy as np
import numpy.linalg as la

matrix = np.array([
    [22, 34, 56],
    [12, 45, 67],
    [89, 90, 23]
])

print(matrix)

determinant = la.det(matrix)
print(determinant)

print("now, let us checkout a commit.")
print("another change")