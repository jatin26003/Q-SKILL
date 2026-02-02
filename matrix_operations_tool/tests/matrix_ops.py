# matrix_ops.py
import numpy as np

def add_matrices(a, b):
    if a.shape != b.shape:
        raise ValueError("Matrices must have same dimensions for addition")
    return a + b

def subtract_matrices(a, b):
    if a.shape != b.shape:
        raise ValueError("Matrices must have same dimensions for subtraction")
    return a - b

def multiply_matrices(a, b):
    if a.shape[1] != b.shape[0]:
        raise ValueError("Invalid matrix dimensions for multiplication")
    return np.dot(a, b)

def transpose_matrix(a):
    return a.T

def determinant_matrix(a):
    if a.shape[0] != a.shape[1]:
        raise ValueError("Determinant requires a square matrix")
    return np.linalg.det(a)

def inverse_matrix(a):
    if a.shape[0] != a.shape[1]:
        raise ValueError("Inverse requires a square matrix")
    return np.linalg.inv(a)
print("Matrix operations module loaded successfully")