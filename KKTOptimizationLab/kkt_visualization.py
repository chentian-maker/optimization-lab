import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path

from kkt_validation import (
    objective,
    objective_gradient,
    constraint_gradient
)


def main():

    # 1. 创建绘图网格
    x1 = np.linspace(-2, 12, 500)
    x2 = np.linspace(-2, 12, 500)

    X1, X2 = np.meshgrid(x1, x2)

    # 2. 计算目标函数值
    Z = objective([X1, X2])

    # 3. 创建画布
    fig, ax = plt.subplots(figsize=(10, 9))

    # 4. 绘制可行域
    ax.fill_between(
        x1,
        10 - x1,
        12,
        color="lightgreen",
        alpha=0.35,
        label="Feasible region"
    )

    # 5. 绘制目标函数等高线
    contours = ax.contour(
        X1,
        X2,
        Z,
        levels=[5, 10, 25, 40, 75, 100, 125, 150],
        colors="steelblue",
        linewidths=1.2
    )

    ax.clabel(
        contours,
        inline=True,
        fontsize=9
    )

    # 6. 单独绘制最优等高线
    optimal_contour = ax.contour(
        X1,
        X2,
        Z,
        levels=[50],
        colors="darkorange",
        linewidths=2.5
    )

    ax.clabel(
        optimal_contour,
        fmt="f = %d",
        fontsize=11
    )

    # 7. 绘制约束边界
    ax.plot(
        x1,
        10 - x1,
        color="black",
        linestyle="--",
        linewidth=2,
        label="Constraint boundary"
    )

    # 8. 设置初始点与理论最优解
    x_start = np.array([1.0, 2.0])
    x_opt = np.array([5.0, 5.0])

    # 9. 绘制初始点
    ax.scatter(
        x_start[0],
        x_start[1],
        color="purple",
        s=100,
        marker="o",
        label="Initial point (1, 2)",
        zorder=5
    )

    # 10. 绘制最优解
    ax.scatter(
        x_opt[0],
        x_opt[1],
        color="red",
        s=220,
        marker="*",
        label="Optimal solution (5, 5)",
        zorder=6
    )

    # 11. 计算梯度
    grad_f = objective_gradient(x_opt)
    grad_g = constraint_gradient(x_opt)

    # 12. 梯度归一化
    grad_f_unit = grad_f / np.linalg.norm(grad_f)
    grad_g_unit = grad_g / np.linalg.norm(grad_g)

    # 13. 绘制目标函数梯度
    ax.quiver(
        *x_opt,
        *(grad_f_unit * 2.5),
        angles="xy",
        scale_units="xy",
        scale=1,
        color="red",
        width=0.007,
        label=r"$\nabla f$",
        zorder=4
    )

    # 14. 绘制约束函数梯度
    ax.quiver(
        *x_opt,
        *(grad_g_unit * 2.5),
        angles="xy",
        scale_units="xy",
        scale=1,
        color="green",
        width=0.007,
        label=r"$\nabla g$",
        zorder=4
    )

    # 15. 设置图像属性
    ax.set_xlabel(r"$x_1$", fontsize=14)
    ax.set_ylabel(r"$x_2$", fontsize=14)

    ax.set_title(
        "Geometric Interpretation of KKT Conditions",
        fontsize=16
    )

    ax.set_xlim(-2, 12)
    ax.set_ylim(-2, 12)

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

    plt.tight_layout()

    # 16. 保存实验图片
    output_dir = Path(__file__).resolve().parent / "results"

    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / "kkt_geometry.png"

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    # 17. 输出实验信息
    print("===== KKT 几何可视化实验 =====")

    print("网格矩阵形状：", X1.shape)
    print("理论最优解：", x_opt)
    print("目标函数梯度：", grad_f)
    print("约束函数梯度：", grad_g)

    print("目标函数单位梯度：", grad_f_unit)
    print("约束函数单位梯度：", grad_g_unit)

    print("图片保存位置：", output_path)

    # 18. 显示图片
    plt.show()


if __name__ == "__main__":
    main()