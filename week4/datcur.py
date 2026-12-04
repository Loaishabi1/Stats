import numpy as np
import matplotlib.pyplot as plt

# Load the data
data = np.loadtxt("curve-data.csv", delimiter=",")

# Separate x and y values
x = data[:,0]
y = data[:,1]

# Fit a cubic curve
p = np.polyfit(x, y, 3)

# Print the equation
print("Cubic fit coefficients:")
print(p)

# Generate points for the fitted curve
x_fit = np.linspace(min(x), max(x), 1000)
y_fit = np.polyval(p, x_fit)

# Plot the original data
plt.scatter(x, y, label="Data")

# Plot the fitted curve
plt.plot(x_fit, y_fit, label="Cubic fit")

# Labels and title
plt.xlabel("x")
plt.ylabel("y")
plt.title("Cubic Curve Fit")
plt.legend()

# Show plot
plt.show()
