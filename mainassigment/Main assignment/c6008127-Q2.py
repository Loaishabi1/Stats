# Question 2
# Uses the Newton-Raphson method with SymPy to solve
# sin(x^2 + 3) = e^x - 5x^3 + 6x^2 - 4
# The equation is rearranged to g(x) = 0 where
# g(x) = sin(x^2 + 3) - e^x + 5x^3 - 6x^2 + 4

import sympy as sp


def newtonRaphson(g, gDerivative, x, startValue):
    
    """Do Newton-Raphson steps from 
    startValue and return the root, or None if it fails."""

    currentX = sp.Float(startValue)
    tolerance = 1e-10
    maxIterations = 50

    for iteration in range(maxIterations):
        gValue = g.subs(x, currentX)
        slopeValue = gDerivative.subs(x, currentX)

        # cannot divide by a zero slope
        if slopeValue == 0:
            return None

        nextX = currentX - gValue / slopeValue

        # stop when the step is very small
        if abs(nextX - currentX) < tolerance:
            return nextX

        currentX = nextX

    return None


def main():

    """Set up the equation and run
      Newton-Raphson from several starting values."""
    
    x = sp.symbols("x")

    # left hand side minus right hand side
    g = sp.sin(x**2 + 3) - (sp.exp(x) - 5 * x**3 + 6 * x**2 - 4)
    gDerivative = sp.diff(g, x)

    print("g(x) =", g)
    print("g'(x) =", gDerivative)

    # more than one root, so try several starting values
    startValues = [-2, -1, -0.5, 0, 0.5, 1, 1.5, 2, 3, 5, 7, 8]
    solutions = []

    for startValue in startValues:
        root = newtonRaphson(g, gDerivative, x, startValue)

        if root == None:
            print("Start", startValue, "did not converge")
            continue

        # keep the root only if it is new
        alreadyFound = False
        for knownRoot in solutions:
            if abs(root - knownRoot) < 1e-6:
                alreadyFound = True
        if alreadyFound == False:
            solutions.append(root)

        print("Start", startValue, "gives x =", root)

    print()
    print("Solutions found:")
    for root in solutions:
        print("x =", root, " g(x) =", g.subs(x, root).evalf())


main()
