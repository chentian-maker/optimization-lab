import numpy as np


def objective(x, y):
    """目标函数：f(x,y) = x² + 3y²"""
    return x**2 + 3 * y**2


def partial_x(x, y):
    """对 x 求偏导"""
    return 2 * x


def partial_y(x, y):
    """对 y 求偏导"""
    return 6 * y


# 设置实验点
x = 2.0
y = 1.0

# 计算函数值
f_value = objective(x, y)

# 计算偏导数
dx = partial_x(x, y)
dy = partial_y(x, y)

# 组合成梯度向量
gradient = np.array([dx, dy])

print("===== 偏导数与梯度实验 =====")
print(f"当前坐标：({x}, {y})")
print(f"函数值：{f_value}")
print(f"对 x 的偏导数：{dx}")
print(f"对 y 的偏导数：{dy}")
print(f"梯度向量：{gradient}")
print(f"梯度形状：{gradient.shape}")

# 梯度下降一步
learning_rate = 0.1
new_point = np.array([x, y]) - learning_rate * gradient

print(f"学习率：{learning_rate}")
print(f"更新后的坐标：{new_point}")
print(f"更新后的函数值：{objective(*new_point)}")