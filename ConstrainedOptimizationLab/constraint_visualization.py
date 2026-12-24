import numpy as np
import matplotlib.pyplot as plt


# 1. 创建坐标网格
x = np.linspace(-2, 8, 500)
y = np.linspace(-2, 8, 500)

X, Y = np.meshgrid(x, y)


# 2. 计算目标函数值
Z = X**2 + 2 * Y**2


# 3. 创建画布
fig, ax = plt.subplots(figsize=(9, 8))


# 4. 绘制目标函数等高线
levels = [2, 5, 10, 16, 24, 35, 50, 70, 90]

contours = ax.contour(
    X, Y, Z,
    levels=levels,
    cmap="viridis",
    linewidths=1.4
)

ax.clabel(
    contours,
    inline=True,
    fontsize=9,
    fmt="%d"
)


# 5. 突出显示最优等高线
ax.contour(
    X, Y, Z,
    levels=[24],
    colors="royalblue",
    linewidths=2.5
)


# 6. 绘制等式约束
constraint_y = 6 - x

ax.plot(
    x,
    constraint_y,
    color="red",
    linestyle="--",
    linewidth=2,
    label="Constraint: x + y = 6"
)


# 7. 绘制无约束最优解
ax.scatter(
    0, 0,
    color="black",
    s=80,
    zorder=5,
    label="Unconstrained optimum (0, 0)"
)


# 8. 绘制有约束最优解
ax.scatter(
    4, 2,
    color="red",
    marker="*",
    s=250,
    zorder=6,
    label="Constrained optimum (4, 2)"
)


# 9. 计算两个梯度
grad_f = np.array([8.0, 8.0])
grad_g = np.array([1.0, 1.0])


# 10. 梯度归一化
grad_f_unit = grad_f / np.linalg.norm(grad_f)
grad_g_unit = grad_g / np.linalg.norm(grad_g)


# 11. 绘制目标函数梯度方向
ax.quiver(
    4, 2,
    grad_f_unit[0] * 3,
    grad_f_unit[1] * 3,
    angles="xy",
    scale_units="xy",
    scale=1,
    color="purple",
    width=0.008,
    label="Gradient of f (scaled)"
)


# 12. 绘制约束函数梯度方向
ax.quiver(
    4, 2,
    grad_g_unit[0] * 1.5,
    grad_g_unit[1] * 1.5,
    angles="xy",
    scale_units="xy",
    scale=1,
    color="orange",
    width=0.012,
    zorder=4,
    label="Gradient of g (scaled)"
)


# 13. 添加最优解文字标注
ax.annotate(
    "Optimal point (4, 2)\nf = 24",
    xy=(4, 2),
    xytext=(5.2, 0.8),
    arrowprops=dict(
        arrowstyle="->",
        color="black"
    ),
    fontsize=11
)


# 14. 设置图形属性
ax.set_title(
    "Equality-Constrained Optimization",
    fontsize=16
)

ax.set_xlabel("x", fontsize=13)
ax.set_ylabel("y", fontsize=13)

ax.set_xlim(-2, 8)
ax.set_ylim(-2, 8)

ax.set_aspect("equal")

ax.grid(
    True,
    linestyle="--",
    alpha=0.3
)

ax.legend(
    loc="upper right",
    fontsize=9
)


# 15. 保存科研图片
plt.tight_layout()

plt.savefig(
    "constraint_optimization.png",
    dpi=300,
    bbox_inches="tight"
)


# 16. 输出梯度验证结果
print("===== 约束优化可视化实验 =====")

print("目标函数梯度：", grad_f)
print("约束函数梯度：", grad_g)

print(
    "梯度方向是否相同：",
    np.allclose(grad_f_unit, grad_g_unit)
)

print(
    "拉格朗日条件是否满足：",
    np.allclose(grad_f - 8 * grad_g, 0)
)

print("图片已保存：constraint_optimization.png")


# 17. 显示图片
plt.show()