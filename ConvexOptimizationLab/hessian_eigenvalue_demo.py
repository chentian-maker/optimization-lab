import numpy as np


# 1. 构建 Hessian 矩阵
H = np.array([
    [6, 2],
    [2, 8]
], dtype=float)


# 2. 计算特征值
eigenvalues = np.linalg.eigvalsh(H)


# 3. 判断矩阵是否正定
is_positive_definite = np.all(eigenvalues > 0)


# 4. 输出实验结果
print("===== Hessian 矩阵特征值实验 =====")

print("\nHessian 矩阵：")
print(H)

print("\n矩阵形状：", H.shape)

print("\n特征值：")
print(eigenvalues)

print("\n最小特征值：", np.min(eigenvalues))
print("最大特征值：", np.max(eigenvalues))

print("\n是否正定：", is_positive_definite)


# 5. 判断对应二次函数的凸性
if is_positive_definite:
    print("该二次函数是严格凸函数")
else:
    print("未通过正定性检查")