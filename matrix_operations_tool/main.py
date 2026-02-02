# main.py
import numpy as np
from matrix_ops import *
from matrix_io import *

def main():
    print("Matrix Operations Tool")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Inverse")

    choice = int(input("Choose operation (1-6): "))

    try:
        if choice in [1, 2, 3]:
            r1 = int(input("Rows Matrix A: "))
            c1 = int(input("Cols Matrix A: "))
            A = input_matrix(r1, c1)

            r2 = int(input("Rows Matrix B: "))
            c2 = int(input("Cols Matrix B: "))
            B = input_matrix(r2, c2)

            if choice == 1:
                result = add_matrices(A, B)
            elif choice == 2:
                result = subtract_matrices(A, B)
            else:
                result = multiply_matrices(A, B)

            display_matrix(result)

        elif choice in [4, 5, 6]:
            r = int(input("Rows: "))
            c = int(input("Cols: "))
            A = input_matrix(r, c)

            if choice == 4:
                display_matrix(transpose_matrix(A))
            elif choice == 5:
                print("Determinant:", determinant_matrix(A))
            else:
                display_matrix(inverse_matrix(A))

        else:
            print("Invalid choice")

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
