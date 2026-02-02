# tests/test_matrix_ops.py
import numpy as np
from matrix_ops import *

def test_add():
    a = np.array([[1, 2], [3, 4]])
    b = np.array([[5, 6], [7, 8]])
    assert np.array_equal(add_matrices(a, b), np.array([[6, 8], [10, 12]]))

def test_multiply():
    a = np.array([[1, 2]])
    b = np.array([[3], [4]])
    assert np.array_equal(multiply_matrices(a, b), np.array([[11]]))

def test_determinant():
    a = np.array([[1, 2], [3, 4]])
    assert round(determinant_matrix(a), 2) == -2.0
