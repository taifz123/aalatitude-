import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# load the cleaned Phyphox export
df = pd.read_csv("Clean_data.csv")

t   = df["Time (s)"].values
lat = df["Latitude (°)"].values
lon = df["Longitude (°)"].values
alt = df["Altitude (m)"].values

# convert degrees to metres.
# 1 deg of latitude is ~111320 m everywhere.
# 1 deg of longitude shrinks toward the poles, so scale by cos(lat).
m_per_deg_lat = 111320
m_per_deg_lon = 111320 * np.cos(np.deg2rad(lat[0]))

# step-by-step movement in each axis
dx = np.diff(lon) * m_per_deg_lon   # east/west
dy = np.diff(lat) * m_per_deg_lat   # north/south
dz = np.diff(alt)                   # vertical

# cumulative distance travelled along each axis (path length, not net displacement)
east_west   = np.concatenate(([0], np.cumsum(np.abs(dx))))
north_south = np.concatenate(([0], np.cumsum(np.abs(dy))))
vertical    = np.concatenate(([0], np.cumsum(np.abs(dz))))

# total 3D path length, for reference
total = np.concatenate(([0], np.cumsum(np.sqrt(dx**2 + dy**2 + dz**2))))

print(f"East/West distance:   {east_west[-1]:.2f} m")
print(f"North/South distance: {north_south[-1]:.2f} m")
print(f"Vertical distance:    {vertical[-1]:.2f} m")
print(f"Total path length:    {total[-1]:.2f} m")

# one subplot per direction, shared time axis
fig, ax = plt.subplots(3, 1, figsize=(8, 8), sharex=True)

ax[0].plot(t, east_west, color="tab:blue")
ax[0].set_title("East/West (Longitude)")
ax[0].set_ylabel("Distance (m)")
ax[0].grid(True)

ax[1].plot(t, north_south, color="tab:green")
ax[1].set_title("North/South (Latitude)")
ax[1].set_ylabel("Distance (m)")
ax[1].grid(True)

ax[2].plot(t, vertical, color="tab:red")
ax[2].set_title("Vertical (Altitude)")
ax[2].set_ylabel("Distance (m)")
ax[2].set_xlabel("Time (s)")
ax[2].grid(True)

plt.tight_layout()
plt.savefig("gps_distances.png", dpi=150)
plt.show()
