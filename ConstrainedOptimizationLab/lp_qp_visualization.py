
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


# 1. 创建结果目录
RESULT_DIR = Path("results")
RESULT_DIR.mkdir(exist_ok=True)


# 2. 创建画布
fig = plt.figure(figsize=(15, 12))


# ==================================
# 图1：LP可行域
# ==================================

ax1 = fig.add_subplot(221)

x = np.linspace(0, 5, 500)

# 两条约束边界
y1 = 8 - 2 * x

y2 = (8 - x) / 2

# 可行域上边界
y_upper = np.minimum(y1, y2)

# 绘制约束边界
ax1.plot(
    x, y1,
    label="2x1 + x2 = 8",
    color="blue"
)

ax1.plot(
    x, y2,
    label="x1 + 2x2 = 8",
    color="orange"
)

# 填充可行域
ax1.fill_between(
    x,
    0,
    y_upper,
    where=(y_upper >= 0),
    interpolate=True,
    color="lightgreen",
    alpha=0.5,
    label="Feasible region"
)

# 可行域顶点
vertices = np.array([
    [0, 0],
    [4, 0],
    [8 / 3, 8 / 3],
    [0, 4]
])

ax1.scatter(
    vertices[:, 0],
    vertices[:, 1],
    color="black",
    s=45,
    zorder=5
)

# 最优解
ax1.scatter(
    8 / 3,
    8 / 3,
    color="red",
    marker="*",
    s=250,
    label="Optimal solution",
    zorder=6
)

ax1.set_xlim(-0.2, 5)
ax1.set_ylim(-0.2, 5)

ax1.set_xlabel("x1")
ax1.set_ylabel("x2")

ax1.set_title("LP Feasible Region")

ax1.set_aspect("equal")
ax1.grid(alpha=0.3)
ax1.legend()


# ==================================
# 图2：LP等高线
# ==================================

ax2 = fig.add_subplot(222)

x_lp = np.linspace(0, 5, 400)

y_lp = np.linspace(0, 5, 400)

X_lp, Y_lp = np.meshgrid(x_lp, y_lp)

Z_lp = 3 * X_lp + 2 * Y_lp

contour_lp = ax2.contour(
    X_lp,
    Y_lp,
    Z_lp,
    levels=[2, 4, 6, 8, 10, 12, 40/3, 16, 18, 20],
    cmap="viridis"
)

ax2.clabel(
    contour_lp,
    inline=True,
    fontsize=8,
    fmt="%.2f"
)

ax2.fill_between(
    x,
    0,
    y_upper,
    where=(y_upper >= 0),
    interpolate=True,
    color="lightgreen",
    alpha=0.4
)

ax2.plot(x, y1, "b--")
ax2.plot(x, y2, "k--")

ax2.scatter(
    8 / 3,
    8 / 3,
    color="red",
    marker="*",
    s=250,
    label="Maximum profit",
    zorder=6
)

ax2.set_xlim(0, 5)
ax2.set_ylim(0, 5)

ax2.set_xlabel("x1")
ax2.set_ylabel("x2")

ax2.set_title("LP Objective Contours")

ax2.set_aspect("equal")
ax2.grid(alpha=0.3)
ax2.legend()


# ==================================
# 图3：QP可行域与等高线
# ==================================

ax3 = fig.add_subplot(223)

x_qp = np.linspace(-2, 4, 400)

y_qp = np.linspace(-2, 4, 400)

X_qp, Y_qp = np.meshgrid(x_qp, y_qp)

Z_qp = X_qp ** 2 + Y_qp ** 2

contour_qp = ax3.contour(
    X_qp,
    Y_qp,
    Z_qp,
    levels=[0.5, 1, 2, 4, 6, 8, 12, 16],
    cmap="plasma"
)

ax3.clabel(
    contour_qp,
    inline=True,
    fontsize=8
)

# 约束边界 x1 + x2 = 2
boundary = 2 - x_qp

ax3.plot(
    x_qp,
    boundary,
    "k--",
    linewidth=2,
    label="x1 + x2 = 2"
)

# 填充可行域
ax3.fill_between(
    x_qp,
    boundary,
    4,
    color="lightgreen",
    alpha=0.4,
    label="Feasible region"
)

# 无约束最优解
ax3.scatter(
    0, 0,
    color="blue",
    s=80,
    label="Unconstrained optimum",
    zorder=5
)

# 约束最优解
ax3.scatter(
    1, 1,
    color="red",
    marker="*",
    s=250,
    label="Constrained optimum",
    zorder=6
)

ax3.set_xlim(-2, 4)
ax3.set_ylim(-2, 4)

ax3.set_xlabel("x1")
ax3.set_ylabel("x2")

ax3.set_title("QP Feasible Region and Contours")

ax3.set_aspect("equal")
ax3.grid(alpha=0.3)
ax3.legend(fontsize=8)


# ==================================
# 图4：QP三维曲面
# ==================================

ax4 = fig.add_subplot(224, projection="3d")

# 不可行区域
Z_infeasible = np.where(
    X_qp + Y_qp < 2,
    Z_qp,
    np.nan
)

# 可行区域
Z_feasible = np.where(
    X_qp + Y_qp >= 2,
    Z_qp,
    np.nan
)

ax4.plot_surface(
    X_qp,
    Y_qp,
    Z_infeasible,
    color="lightgray",
    alpha=0.35
)

ax4.plot_surface(
    X_qp,
    Y_qp,
    Z_feasible,
    cmap="viridis",
    alpha=0.8
)

# 三维约束边界
z_boundary = x_qp ** 2 + boundary ** 2

ax4.plot(
    x_qp,
    boundary,
    z_boundary,
    color="red",
    linewidth=3,
    label="Constraint boundary"
)

ax4.scatter(
    1, 1, 2,
    color="red",
    marker="*",
    s=200,
    label="Optimal solution"
)

ax4.set_xlabel("x1")
ax4.set_ylabel("x2")
ax4.set_zlabel("f(x1, x2)")

ax4.set_title("QP Objective Surface")

ax4.legend(fontsize=8)


# ==================================
# 保存实验图像
# ==================================

plt.tight_layout()

plt.savefig(
    RESULT_DIR / "lp_qp_visualization.png",
    dpi=300,
    bbox_inches="tight"
)

print("===== LP与QP可视化实验 =====")

print("LP最优解：", [8 / 3, 8 / 3])

print("LP最大利润：", 40 / 3)

print("QP最优解：", [1, 1])

print("QP最小目标值：", 2)

print("图像已保存至 results/lp_qp_visualization.png")

plt.show()