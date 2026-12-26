import numpy as np


def dominates(a, b):
    """判断个体 a 是否 Pareto 支配个体 b。"""

    return np.all(a <= b) and np.any(a < b)


def find_non_dominated(F):
    """寻找当前种群中的所有非支配解。"""

    n = len(F)

    is_non_dominated = np.ones(n, dtype=bool)

    for i in range(n):
        for j in range(n):

            if i == j:
                continue

            if dominates(F[j], F[i]):
                is_non_dominated[i] = False
                break

    return is_non_dominated


def main():

    print("===== Pareto 支配关系验证实验 =====")

    # 定义目标函数矩阵
    F = np.array([
        [1, 6],  # A
        [2, 4],  # B
        [3, 3],  # C
        [4, 2],  # D
        [5, 1],  # E
        [3, 5],  # F
        [5, 4],  # G
        [6, 6],  # H
    ], dtype=float)

    names = np.array(list("ABCDEFGH"))

    print("\n目标函数矩阵：")
    print(F)

    print("\n===== 支配关系测试 =====")

    print("B 是否支配 F：", dominates(F[1], F[5]))
    print("C 是否支配 G：", dominates(F[2], F[6]))
    print("A 是否支配 B：", dominates(F[0], F[1]))
    print("A 是否支配 A：", dominates(F[0], F[0]))

    # 寻找非支配解
    mask = find_non_dominated(F)

    print("\n===== 非支配解识别 =====")

    print("布尔掩码：", mask)
    print("非支配个体：", names[mask])
    print("被支配个体：", names[~mask])

    print("\n非支配解目标函数矩阵：")
    print(F[mask])

    print("\n===== 正确性验证 =====")

    expected = np.array([
        True, True, True, True,
        True, False, False, False
    ])

    print("非支配解数量：", np.sum(mask))
    print("识别结果是否正确：", np.array_equal(mask, expected))

    assert np.array_equal(mask, expected)

    print("\n全部检查通过！")


if __name__ == "__main__":
    main()