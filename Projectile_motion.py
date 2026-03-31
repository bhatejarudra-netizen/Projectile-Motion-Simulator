import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ==============================
# ⚙️ CONSTANT
# ==============================
g = 9.8  # gravity

# ==============================
# 📐 FUNCTION
# ==============================
def projectile_motion(velocity, angle):
    theta = math.radians(angle)

    vx = velocity * math.cos(theta)
    vy = velocity * math.sin(theta)

    time_of_flight = (2 * vy) / g
    range_ = vx * time_of_flight
    max_height = (vy ** 2) / (2 * g)

    t = np.linspace(0, time_of_flight, num=200)
    x = vx * t
    y = vy * t - 0.5 * g * t**2

    return x, y, vx, vy, time_of_flight, range_, max_height

# ==============================
# 🚀 INPUT
# ==============================
velocity = float(input("Enter initial velocity (m/s): "))
angles = list(map(float, input("Enter angles (comma separated): ").split(',')))

# ==============================
# 📊 MULTI-ANGLE GRAPH
# ==============================
plt.figure(figsize=(10, 6))

for angle in angles:
    x, y, vx, vy, tof, rng, mh = projectile_motion(velocity, angle)

    print(f"\n--- Angle: {angle}° ---")
    print(f"Vx: {round(vx,2)} m/s")
    print(f"Vy: {round(vy,2)} m/s")
    print(f"Time of Flight: {round(tof,2)} s")
    print(f"Range: {round(rng,2)} m")
    print(f"Max Height: {round(mh,2)} m")

    plt.plot(x, y, label=f"{angle}°")

plt.title("Projectile Motion (Multiple Angles)")
plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.grid(color='blue', linestyle='--', linewidth=0.6)
plt.legend()

plt.show()

# ==============================
# 🎬 ANIMATION (FIXED)
# ==============================
angle_anim = float(input("\nEnter one angle for animation: "))
x, y, _, _, _, _, _ = projectile_motion(velocity, angle_anim)

fig, ax = plt.subplots()
ax.set_xlim(0, max(x))
ax.set_ylim(0, max(y) + 5)

line, = ax.plot([], [], lw=2)
point, = ax.plot([], [], 'ro')

ax.set_title("Projectile Animation")
ax.set_xlabel("Distance (m)")
ax.set_ylabel("Height (m)")
ax.grid()

# INIT FUNCTION (IMPORTANT)
def init():
    line.set_data([], [])
    point.set_data([], [])
    return line, point

# UPDATE FUNCTION
def update(frame):
    line.set_data(x[:frame], y[:frame])
    point.set_data([x[frame]], [y[frame]])
    return line, point

# ANIMATION OBJECT (MUST BE STORED)
ani = FuncAnimation(
    fig,
    update,
    frames=len(x),
    init_func=init,
    interval=20,
    blit=True
)

plt.show()