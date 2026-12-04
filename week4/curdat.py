import numpy as np
import matplotlib.pyplot as plt

# gets the data from other file
data = np.loadtxt("curve-data.csv", delimiter=",")

# into x and y values
x = data[:, 0]
y = data[:, 1]


coeffs = np.polyfit(x, y, 3)

# Extract coefficients
a, b, c, d = coeffs

# Print the fitted function
print("The fitted cubic equation is:")
print(f"y = {a:.6f}x^3 + {b:.6f}x^2 + {c:.6f}x + {d:.6f}")


x_fit = np.linspace(min(x), max(x), 500)

#  corresponding y values
y_fit = np.polyval(coeffs, x_fit)

# Plot original data
plt.scatter(x, y, color="blue", label="Original Data")

# Plot fitted curve
plt.plot(x_fit, y_fit, color="red", linewidth=2, label="Cubic Fit")

# Labels and title
plt.xlabel("x")
plt.ylabel("y")
plt.title("Cubic Curve Fit to Data")
plt.legend()

plt.show()
