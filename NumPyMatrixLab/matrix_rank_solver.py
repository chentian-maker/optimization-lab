import numpy as np


def analyze_system(A, b):

    # 获取未知数数量
    n = A.shape[1]

    # 构建增广矩阵
    augmented = np.column_stack((A, b))

    # 计算矩阵的秩
    rank_A = np.linalg.matrix_rank(A)

    rank_augmented = np.linalg.matrix_rank(augmented)

    print("系数矩阵：")
    print(A)

    print("增广矩阵：")
    print(augmented)

    print("未知数数量：", n)
    print("系数矩阵的秩：", rank_A)
    print("增广矩阵的秩：", rank_augmented)

    # 判断解的情况
    if rank_A < rank_augmented:

        print("方程组无解")

    elif rank_A == n:

        print("方程组存在唯一解")

        if A.shape[0] == n:
            x = np.linalg.solve(A, b)
        else:
            x = np.linalg.lstsq(A, b, rcond=None)[0]

        print("方程组的解：", x)

        # 验证计算结果
        print("结果验证：", np.allclose(A @ x, b))

    else:

        print("方程组存在无穷多解")

    print("-" * 40)


if __name__ == "__main__":

    print("===== 实验1：唯一解 =====")

    A1 = np.array([
        [2, 1],
        [1, 3]
    ], dtype=float)

    b1 = np.array([5, 5], dtype=float)

    analyze_system(A1, b1)


    print("===== 实验2：无穷多解 =====")

    A2 = np.array([
        [1, 2],
        [2, 4]
    ], dtype=float)

    b2 = np.array([3, 6], dtype=float)

    analyze_system(A2, b2)


    print("===== 实验3：无解 =====")

    A3 = np.array([
        [1, 2],
        [2, 4]
    ], dtype=float)

    b3 = np.array([3, 8], dtype=float)

    analyze_system(A3, b3)