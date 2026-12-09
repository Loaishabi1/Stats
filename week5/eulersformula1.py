from matplotlib import pyplot as plt
import math

#  derivative dy/dx = 2x²y
def f(x, y):
    return 2 * x**2 * y

x = 0
y = 1
h = 0.05

x_value = [x]
y_value = [y]

print("Starting values:")
print("x =", x, "y =", y)

# Euler Method
for step in range(20):

    y = y + h * f(x, y)
    x = x + h

    print("x =", round(x, 2), "y =", y)

    x_value.append(x)
    y_value.append(y)

# Work out values for comparison
exact_value = []

for value in x_value:
    exact_value.append(math.exp((2/3) * value**3))

# Draw plot graph
plt.plot(x_value, y_value, label="Euler Method")
plt.plot(x_value, exact_value, label="Solution")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Euler's Method for dy/dx = 2x²y")

plt.legend()
plt.show()

# Error at x = 1
approx = y_value[-1]
exact = exact_value[-1]

error = ((approx - exact) / exact) * 100

print("Percentage error =", error, "%")
