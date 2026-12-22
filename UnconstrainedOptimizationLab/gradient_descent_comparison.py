import numpy as np

from hessian_stability_demo import (
    objective,
    gradient,
    hessian
)


def gradient_descent(
    x0,
    alpha,
    max_iter=500,
    tol=1e-6
):
    # 复制初始位置，避免修改原始数据
    x = x0.copy()

    # 保存每一次迭代的数据
    history = []

    # 开始迭代
    for k in range(max_iter + 1):

        # 计算目标函数值
        f = objective(x)

        # 计算梯度
        g = gradient(x)

        # 计算梯度的二范数
        grad_norm = np.linalg.norm(g)

        # 保存当前迭代信息
        history.append({
            "iteration": k,
            "x1": x[0],
            "x2": x[1],
            "objective": f,
            "grad_norm": grad_norm
        })

        # 停止条件1：数值异常或发散
        if not np.isfinite(f) or f > 1e12:
            status = "发散保护"
            break

        # 停止条件2：梯度范数足够小
        if grad_norm < tol:
            status = "收敛"
            break

        # 停止条件3：达到最大迭代次数
        if k == max_iter:
            status = "达到迭代上限"
            break

        # 梯度下降核心公式
        x = x - alpha * g

    return x, f, k, status, history


def main():

    print("===== 多维梯度下降对比实验 =====")

    # 初始位置
    x0 = np.array([3.0, 2.0])

    # 获取 Hessian 矩阵
    H = hessian()

    # 计算特征值
    eigenvalues = np.linalg.eigvalsh(H)

    lambda_min = np.min(eigenvalues)
    lambda_max = np.max(eigenvalues)

    # 计算理论最优固定学习率
    alpha_opt = 2 / (lambda_max + lambda_min)

    print("\n初始位置：", x0)
    print("初始目标函数值：", objective(x0))
    print("最小特征值：", lambda_min)
    print("最大特征值：", lambda_max)
    print("理论最优学习率：", alpha_opt)

    # 不同的学习率
    learning_rates = [
        0.01,
        0.05,
        0.10,
        0.15,
        alpha_opt,
        0.19,
        0.20,
        0.25,
        0.50
    ]

    print("\n===== 实验结果 =====")

    for alpha in learning_rates:

        x, f, iterations, status, history = (
            gradient_descent(x0, alpha)
        )

        # 计算理论谱半径
        rho = np.max(
            np.abs(1 - alpha * eigenvalues)
        )

        print(
            f"学习率={alpha:.6f}  "
            f"谱半径={rho:.4f}  "
            f"迭代次数={iterations:3d}  "
            f"最终函数值={f:.6e}  "
            f"状态={status}"
        )

    print("\n===== 数据检查 =====")

    print("原始位置：", x0)

    print(
        "初始位置未被修改：",
        np.array_equal(x0, [3.0, 2.0])
    )


if __name__ == "__main__":
    main()