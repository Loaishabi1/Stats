# Question 1
# Reads input.csv with NumPy, makes a SymPy function from column A
# and a 5 x 5 matrix from columns B to F.

import numpy as np
import sympy as sp


def partA(columnA):
    """Build f(x) from column A and print f(7), the second derivative and the integral."""
    x = sp.symbols("x")

    a1 = columnA[0]
    a2 = columnA[1]
    a3 = columnA[2]
    a4 = columnA[3]
    a5 = columnA[4]

    f = a1 * sp.cos(a2 * x + a3) + a4 * sp.exp(-a5 * x)
    print("f(x) =", f)

    # i. f(7)
    valueAtSeven = f.subs(x, 7)
    print("f(7) =", valueAtSeven.evalf())

    # ii. second derivative
    secondDerivative = sp.diff(f, x, 2)
    print("d2f/dx2 =", secondDerivative)

    # iii. integral from pi to 2*sqrt(10)
    integralValue = sp.integrate(f, (x, sp.pi, 2 * sp.sqrt(10)))
    print("Integral from pi to 2*sqrt(10) =", integralValue.evalf())


def partB(matrixA):
    """Print A^4, det(A), inverse of A, eigenvalues and eigenvectors."""
    print("Matrix A =")
    print(matrixA)

    # i. A^4 using matrix multiplication
    matrixPower4 = np.linalg.matrix_power(matrixA, 4)
    print("A^4 =")
    print(matrixPower4)

    # ii. determinant
    determinant = np.linalg.det(matrixA)
    print("det(A) =", determinant)

    # iii. inverse
    if determinant == 0:
        print("A has no inverse because det(A) is 0")
    else:
        inverseMatrix = np.linalg.inv(matrixA)
        print("A^-1 =")
        print(inverseMatrix)

    # iv and v. eigenvalues and eigenvectors
    eigenValues, eigenVectors = np.linalg.eig(matrixA)
    print("Eigenvalues of A =")
    print(eigenValues)
    print("Eigenvectors of A (one per column) =")
    print(eigenVectors)


def main():
    """Read the csv file and run part (a) and part (b)."""
    fileName = "input.csv"

    try:
        data = np.loadtxt(fileName, delimiter=",")
    except:
        print("Could not read", fileName, "- check the file exists and only has numbers")
        return

    if data.shape != (5, 6):
        print("The file should have 5 rows and 6 columns")
        return

    columnA = data[:, 0]      # column A
    matrixA = data[:, 1:6]    # columns B to F

    print("Part (a)")
    partA(columnA)
    print()
    print("Part (b)")
    partB(matrixA)


main()
