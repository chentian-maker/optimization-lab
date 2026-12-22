import numpy as np


# 1. 定义目标函数
def objective(x):
    return x[0] ** 2 + 5 * x[1] ** 2


# 2. 定义梯度
def gradient(x):
    return np.array([
        2 * x[0],
        10 * x[1]
    ])


# 3. 定义 Hessian 矩阵
def hessian():
    return np.array([
        [2.0, 0.0],
        [0.0, 10.0]
    ])


def main():

    print("===== Hessian 与收敛条件实验 =====")

    # 4. 设置初始决策变量
    x = np.array([3.0, 2.0])

    # 5. 计算函数值和梯度
    f = objective(x)
    g = gradient(x)

    # 6. 获取 Hessian 矩阵
    H = hessian()

    print("\n初始位置：", x)
    print("目标函数值：", f)
    print("梯度：", g)

    print("\nHessian 矩阵：")
    print(H)

    # 7. 计算特征值
    eigenvalues = np.linalg.eigvalsh(H)

    print("\n特征值：", eigenvalues)

    # 8. 判断矩阵是否正定
    is_positive_definite = np.all(eigenvalues > 0)

    print("是否正定：", is_positive_definite)

    # 9. 计算最大特征值
    lambda_max = np.max(eigenvalues)

    print("最大特征值：", lambda_max)

    # 10. 计算学习率上界
    alpha_max = 2 / lambda_max

    print("理论学习率上界：", alpha_max)

    # 11. 测试不同学习率
    learning_rates = [0.01, 0.05, 0.1, 0.15,
                      0.19, 0.2, 0.25, 0.5]

    print("\n===== 学习率稳定性检查 =====")

    for alpha in learning_rates:

        # 构造迭代矩阵
        A = np.eye(2) - alpha * H

        # 计算迭代矩阵特征值
        eig_A = np.linalg.eigvalsh(A)

        # 计算谱半径
        rho = np.max(np.abs(eig_A))

        if np.isclose(rho, 1.0):
            status = "临界状态"
        elif rho < 1:
            status = "收敛"
        else:
            status = "不稳定"

        print(
            f"学习率={alpha:.2f}  "
            f"谱半径={rho:.4f}  "
            f"状态={status}"
        )


if __name__ == "__main__":
    main()