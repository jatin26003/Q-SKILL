# matrix_io.py
import numpy as np

def input_matrix(rows, cols):
    matrix = []
    print(f"Enter matrix values row by row ({rows}x{cols}):")
    for i in range(rows):
        row = list(map(float, input().split()))
        if len(row) != cols:
            raise ValueError("Incorrect number of columns")
        matrix.append(row)
    return np.array(matrix)

def display_matrix(matrix):
    print("Result:")
    print(matrix)
