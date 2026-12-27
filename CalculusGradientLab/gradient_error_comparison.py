
import numpy as np

# 目标函数
def objective(x):
    return x[0] ** 2 + 3 * x[1] ** 2 + 2 * x[0] * x[1]


# 解析梯度
def analytical_gradient(x):
    return np.array([
        2 * x[0] + 2 * x[1],
        6 * x[1] + 2 * x[0]
    ])


# 前向差分
def forward_difference(f, x, h):
    grad = np.zeros(len(x))

    for i in range(len(x)):
        x_new = x.copy()
        x_new[i] += h

        grad[i] = (f(x_new) - f(x)) / h

    return grad


# 中心差分
def central_difference(f, x, h):
    grad = np.zeros(len(x))

    for i in range(len(x)):
        x_plus = x.copy()
        x_minus = x.copy()

        x_plus[i] += h
        x_minus[i] -= h

        grad[i] = (
            f(x_plus) - f(x_minus)
        ) / (2 * h)

    return grad


if __name__ == "__main__":

    x = np.array([1.5, 1.0])

    exact_grad = analytical_gradient(x)

    # 不同的差分步长
    step_sizes = [
        1e-1,
        1e-3,
        1e-5,
        1e-7,
        1e-9
    ]

    print("===== 梯度误差对比实验 =====")
    print("解析梯度：", exact_grad)

    print("\n误差定义：")
    print("误差 = 数值梯度与解析梯度之差的绝对值最大值")

    print("\n" + "-" * 78)
    print(
        f"{'步长 h':<14}"
        f"{'前向差分误差':<22}"
        f"{'中心差分误差':<22}"
    )
    print("-" * 78)

    for h in step_sizes:

        forward_grad = forward_difference(
            objective, x, h
        )

        central_grad = central_difference(
            objective, x, h
        )

        forward_error = np.max(
            np.abs(forward_grad - exact_grad)
        )

        central_error = np.max(
            np.abs(central_grad - exact_grad)
        )

        print(
            f"{h:<14.1e}"
            f"{forward_error:<22.10e}"
            f"{central_error:<22.10e}"
        )

    print("-" * 78)
    print("实验结束")
