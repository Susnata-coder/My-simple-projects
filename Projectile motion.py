import matplotlib.pyplot as plt
import math 

v0 = 20
angle = 45
g = 9.8
theta = math.radians(angle)

times = [t/100 for t in range (100)]
x_vals = [v0*math.cos(theta)*t for t in times]
y_vals = [v0*math.cos(theta)*t - 0.5*g*t**2 for t in times]

plt.plot(x_vals, y_vals)
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Projectile Motion")
plt.show()