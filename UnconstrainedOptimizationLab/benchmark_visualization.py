import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

from benchmark_functions import rosenbrock


# 创建结果目录
result_dir = Path("results")
result_dir.mkdir(exist_ok=True)


# 1. Sphere网格数据
x1 = np.linspace(-5, 5, 300)
y1 = np.linspace(-5, 5, 300)

X1, Y1 = np.meshgrid(x1, y1)

Z1 = X1 ** 2 + Y1 ** 2


# 2. Rosenbrock网格数据
x2 = np.linspace(-2, 2, 300)
y2 = np.linspace(-1, 3, 300)

X2, Y2 = np.meshgrid(x2, y2)

Z2 = rosenbrock((X2, Y2))


# 3. 创建画布
fig = plt.figure(figsize=(14, 11))


# 4. Sphere三维曲面
ax1 = fig.add_subplot(221, projection="3d")

ax1.plot_surface(
    X1, Y1, Z1,
    cmap="viridis",
    alpha=0.9
)

ax1.scatter(
    0, 0, 0,
    color="red",
    s=80,
    label="Global minimum"
)

ax1.set_title("Sphere Function")
ax1.set_xlabel("x")
ax1.set_ylabel("y")
ax1.set_zlabel("f(x,y)")
ax1.legend()


# 5. Rosenbrock三维曲面
ax2 = fig.add_subplot(222, projection="3d")

ax2.plot_surface(
    X2, Y2, Z2,
    cmap="plasma",
    alpha=0.9
)

ax2.scatter(
    1, 1, 0,
    color="red",
    s=80,
    label="Global minimum"
)

ax2.set_title("Rosenbrock Function")
ax2.set_xlabel("x")
ax2.set_ylabel("y")
ax2.set_zlabel("f(x,y)")
ax2.legend()


# 6. Sphere等高线
ax3 = fig.add_subplot(223)

contour1 = ax3.contour(
    X1, Y1, Z1,
    levels=20,
    cmap="viridis"
)

ax3.scatter(
    0, 0,
    color="red",
    marker="*",
    s=180,
    label="Optimum (0, 0)"
)

ax3.set_title("Sphere Contours")
ax3.set_xlabel("x")
ax3.set_ylabel("y")
ax3.set_aspect("equal")
ax3.grid(alpha=0.2)
ax3.legend()

fig.colorbar(contour1, ax=ax3)


# 7. Rosenbrock等高线
ax4 = fig.add_subplot(224)

contour2 = ax4.contour(
    X2, Y2, Z2,
    levels=np.logspace(-2, 3, 25),
    cmap="plasma"
)

ax4.scatter(
    1, 1,
    color="red",
    marker="*",
    s=180,
    label="Optimum (1, 1)"
)

ax4.set_title("Rosenbrock Contours")
ax4.set_xlabel("x")
ax4.set_ylabel("y")
ax4.set_aspect("equal")
ax4.grid(alpha=0.2)
ax4.legend()

fig.colorbar(contour2, ax=ax4)


# 8. 保存图像
plt.tight_layout()

plt.savefig(
    result_dir / "benchmark_functions.png",
    dpi=300,
    bbox_inches="tight"
)

print("===== Benchmark Visualization =====")

print("Sphere grid shape:", X1.shape)

print("Rosenbrock grid shape:", X2.shape)

print("Figure saved successfully.")

plt.show()