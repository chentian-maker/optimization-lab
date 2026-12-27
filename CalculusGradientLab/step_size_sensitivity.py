
import numpy as np


# 1. 目标函数
def f(x):
    return x[0]**2 + 3*x[1]**2 + 2*x[0]*x[1]


# 2. 解析梯度
def analytical_gradient(x):
    return np.array([
        2*x[0] + 2*x[1],
        6*x[1] + 2*x[0]
    ])


# 3. 前向差分
def forward_difference(x, h):
    grad = np.zeros_like(x)

    for i in range(len(x)):
        x_new = x.copy()
        x_new[i] += h

        grad[i] = (f(x_new) - f(x)) / h

    return grad


# 4. 中心差分
def central_difference(x, h):
    grad = np.zeros_like(x)

    for i in range(len(x)):
        x_plus = x.copy()
        x_minus = x.copy()

        x_plus[i] += h
        x_minus[i] -= h

        grad[i] = (
            f(x_plus) - f(x_minus)
        ) / (2*h)

    return grad


# 5. 设置实验参数
x = np.array([1.0, 2.0])

true_grad = analytical_gradient(x)

step_sizes = [
    1e-1, 1e-2, 1e-3, 1e-4,
    1e-5, 1e-6, 1e-7, 1e-8,
    1e-9, 1e-10, 1e-11, 1e-12
]


# 6. 开始实验
print("===== 步长敏感性实验 =====")

print("解析梯度：", true_grad)

print("\n步长\t\t前向差分误差\t中心差分误差")

for h in step_sizes:

    forward_grad = forward_difference(x, h)
    central_grad = central_difference(x, h)

    forward_error = np.linalg.norm(
        forward_grad - true_grad
    )

    central_error = np.linalg.norm(
        central_grad - true_grad
    )

    print(
        f"{h:.0e}\t\t"
        f"{forward_error:.8e}\t"
        f"{central_error:.8e}"
    )
