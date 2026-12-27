
import numpy as np

# 目标函数：f(x) = x²
def objective(x):
    return x ** 2

# 梯度：f'(x) = 2x
def gradient(x):
    return 2 * x

# 梯度下降算法
def gradient_descent(start_x, learning_rate, iterations):

    x = start_x

    print("===== 梯度下降实验 =====")
    print(f"初始位置：{x}")
    print(f"学习率：{learning_rate}")
    print()

    for i in range(iterations):

        grad = gradient(x)

        # 根据梯度更新位置
        x = x - learning_rate * grad

        # 输出迭代信息
        if i % 10 == 0 or i == iterations - 1:
            print(
                f"第 {i + 1:3d} 次迭代："
                f"x = {x:.6f}, "
                f"f(x) = {objective(x):.8f}"
            )

    print("\n===== 实验结果 =====")
    print(f"最终位置：{x:.8f}")
    print(f"最终函数值：{objective(x):.10f}")


if __name__ == "__main__":

    gradient_descent(
        start_x=4.0,
        learning_rate=0.1,
        iterations=100
    )
