import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import UnivariateSpline

x = [0, 5, 12, 18, 25, 30, 42, 50, 62, 70, 85, 100]
z = [10.2, 11.5, 14.8, 18.1, 17.5, 12.0, 8.5, 9.1, 15.2, 22.0, 24.5, 25.0]

s0 = UnivariateSpline(x, z, s=0)
s5 = UnivariateSpline(x, z, s=5.0)

print(s5.integral(0, 100))

xs = np.linspace(0, 100, 200)

plt.figure(figsize=(10, 6))

plt.plot(x, z, 'ko', xs, s0(xs), 'r--', xs, s5(xs), 'b-')

plt.grid(True)

plt.show()