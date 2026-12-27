
import numpy as np
import matplotlib.pyplot as plt

# 目标函数：f(x) = x²
def objective(x):
    return x ** 2


# 梯度：f'(x) = 2x
def gradient(x):
    return 2 * x


# 不同的学习率
learning_rates = [0.01, 0.1, 0.9, 1.1]

# 实验参数
iterations = 50
start_x = 4.0

plt.figure(figsize=(10, 6))

print("===== 学习率对比实验 =====")

for lr in learning_rates:

    x = start_x
    history = []

    for i in range(iterations):

        # 记录当前函数值
        history.append(objective(x))

        # 梯度下降更新
        x = x - lr * gradient(x)

    # 绘制当前学习率的收敛曲线
    plt.plot(
        range(iterations),
        history,
        label=f"Learning Rate = {lr}"
    )

    print(f"\n学习率：{lr}")
    print(f"最终位置：{x:.8f}")
    print(f"最终函数值：{objective(x):.8f}")

print("\n===== 实验结束 =====")

plt.xlabel("Iteration")
plt.ylabel("Objective Value")
plt.title("Gradient Descent Learning Rate Comparison")

# 使用对数对称坐标，方便观察发散曲线
plt.yscale("symlog")

plt.legend()
plt.grid(True)

plt.show()
