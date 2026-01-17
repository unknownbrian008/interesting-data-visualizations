import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import cm
import plotly.express as px

# ---- Generate Data ----
np.random.seed(42)
x = np.linspace(0, 10, 300)
y = np.sin(x) + np.random.normal(scale=0.3, size=300)
df = pd.DataFrame({
    "x": x,
    "y": y,
    "category": np.random.choice(["A", "B", "C"], size=300)
})

# ===========================================================
# 1. MATPLOTLIB: Smooth Line + Confidence Interval Ribbon
# ===========================================================
plt.figure(figsize=(10, 4))
plt.plot(df["x"], df["y"], label="Signal", color="blue")
plt.fill_between(df["x"], df["y"] - 0.25, df["y"] + 0.25, alpha=0.2)
plt.title("Line Plot with Confidence Ribbon")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True)
plt.show()

# ===========================================================
# 2. MATPLOTLIB: 3D Surface Plot
# ===========================================================
X = np.linspace(-5, 5, 50)
Y = np.linspace(-5, 5, 50)
XX, YY = np.meshgrid(X, Y)
Z = np.sin(np.sqrt(XX**2 + YY**2))

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection="3d")
ax.plot_surface(XX, YY, Z, cmap=cm.viridis)
ax.set_title("3D Wave Surface Plot")
plt.show()

# ===========================================================
# 3. PLOTLY: Interactive Scatterplot
# ===========================================================
fig = px.scatter(
    df,
    x="x",
    y="y",
    color="category",
    title="Interactive Scatterplot with Categories",
    template="plotly_dark"
)
fig.show()

# ===========================================================
# 4. PLOTLY: Animated Visualization (Wave Propagation)
# ===========================================================
t = np.linspace(0, 4 * np.pi, 50)

df_anim = pd.DataFrame({
    "x": np.tile(x, len(t)),
    "y": np.sin(np.tile(x, len(t)) + np.repeat(t, len(x))),
    "frame": np.repeat(range(len(t)), len(x))
})

fig = px.scatter(
    df_anim,
    x="x",
    y="y",
    animation_frame="frame",
    title="Animated Wave Propagation",
    range_y=[-2, 2]
)
fig.show()
