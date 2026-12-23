import numpy as np
import matplotlib.pyplot as plt

from matrix_definiteness import classify_matrix


# 1. 定义四个目标函数
def convex_function(x, y):
    return x**2 + y**2


def concave_function(x, y):
    return -x**2 - y**2


def saddle_function(x, y):
    return x**2 - y**2


def nonconvex_function(x, y):
    return x**4 - 4*x**2 + y**2 + 0.5*x


# 2. 构建二维坐标网格
x = np.linspace(-2, 2, 150)
y = np.linspace(-2, 2, 150)

X, Y = np.meshgrid(x, y)


# 3. 设置实验对象
functions = [
    ("Strictly Convex", convex_function),
    ("Strictly Concave", concave_function),
    ("Saddle Surface", saddle_function),
    ("Non-convex Surface", nonconvex_function)
]


# 4. 创建画布
fig = plt.figure(figsize=(14, 11))

fig.suptitle(
    "Convexity and Optimization Landscapes",
    fontsize=18,
    fontweight="bold"
)


# 5. 绘制四个三维曲面
for i, (title, func) in enumerate(functions, start=1):

    ax = fig.add_subplot(2, 2, i, projection="3d")

    Z = func(X, Y)

    surface = ax.plot_surface(
        X, Y, Z,
        cmap="viridis",
        edgecolor="none",
        alpha=0.95
    )

    ax.set_title(title, fontsize=14)

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("f(x, y)")

    ax.view_init(elev=28, azim=-55)

    fig.colorbar(
        surface,
        ax=ax,
        shrink=0.6,
        pad=0.1
    )


# 6. 保存实验图片
plt.tight_layout(rect=[0, 0, 1, 0.96])

plt.savefig(
    "convex_surfaces.png",
    dpi=300,
    bbox_inches="tight"
)


# 7. 验证不同位置的 Hessian 矩阵
print("===== 三维函数曲面实验 =====")

print("\n坐标网格形状：", X.shape)

print("\n===== Hessian 定性验证 =====")

hessians = {
    "凸函数": [[2, 0], [0, 2]],
    "凹函数": [[-2, 0], [0, -2]],
    "鞍形函数": [[2, 0], [0, -2]],
    "非凸函数 x=0": [[-8, 0], [0, 2]],
    "非凸函数 x=1": [[4, 0], [0, 2]],
}

for name, H in hessians.items():

    result, eigenvalues = classify_matrix(H)

    print(f"\n{name}")
    print("特征值：", eigenvalues)
    print("判断结果：", result)


print("\n图片已保存：convex_surfaces.png")

plt.show()