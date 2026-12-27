
import numpy as np

# 二维目标函数
def objective(x):
    return x[0] ** 2 + 3 * x[1] ** 2 + 2 * x[0] * x[1]


# 前向差分
def forward_difference(f, x, h=1e-5):

    n = len(x)
    grad = np.zeros(n)

    for i in range(n):
        x_new = x.copy()
        x_new[i] += h

        grad[i] = (f(x_new) - f(x)) / h

    return grad


# 中心差分
def central_difference(f, x, h=1e-5):

    n = len(x)
    grad = np.zeros(n)

    for i in range(n):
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

    print("===== 有限差分实验 =====")
    print("当前决策变量：", x)
    print("目标函数值：", objective(x))

    forward_grad = forward_difference(
        objective, x
    )

    central_grad = central_difference(
        objective, x
    )

    print("\n前向差分梯度：")
    print(forward_grad)

    print("\n中心差分梯度：")
    print(central_grad)
