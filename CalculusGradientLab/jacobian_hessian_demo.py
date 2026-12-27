import numpy as np


# 两个目标函数
def objective_1(x, y):
    return x**2 + y**2


def objective_2(x, y):
    return 2*x + 3*y


# Jacobian：一阶偏导矩阵
def calculate_jacobian(x, y):
    return np.array([
        [2*x, 2*y],
        [2, 3]
    ])


# Hessian：二阶偏导矩阵
def calculate_hessian(x, y):
    return np.array([
        [2, 0],
        [0, 6]
    ])


x = 1.0
y = 2.0

# 计算目标函数值
F = np.array([
    objective_1(x, y),
    objective_2(x, y)
])

# 计算 Jacobian
J = calculate_jacobian(x, y)

# 计算 Hessian
H = calculate_hessian(x, y)

print("===== Jacobian 与 Hessian 实验 =====")

print("\n目标函数值：")
print(F)

print("\nJacobian 矩阵：")
print(J)
print("Jacobian 形状：", J.shape)

print("\nHessian 矩阵：")
print(H)
print("Hessian 形状：", H.shape)

# Hessian 特征值
eigenvalues = np.linalg.eigvalsh(H)

print("\nHessian 特征值：")
print(eigenvalues)

print("\nHessian 是否正定：")
print(np.all(eigenvalues > 0))