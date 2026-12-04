import numpy as np
import matplotlib.pyplot as plt

# Load the data
data = np.loadtxt("curve-data.csv", delimiter=",")

# Split into x and y values
x = data[:, 0]
y = data[:, 1]

# Fit a cubic polynomial
coeffs = np.polyfit(x, y, 3)

# Extract coefficients
a, b, c, d = coeffs

# Print the fitted function
print("Fitted cubic curve:")
print(f"y = {a:.6f}x^3 + {b:.6f}x^2 + {c:.6f}x + {d:.6f}")

# Generate smooth x values for plotting
x_fit = np.linspace(min(x), max(x), 500)

# Calculate corresponding y values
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
