import numpy as np


def classify_matrix(H, tol=1e-10):
    """根据特征值判断实对称矩阵的定性。"""

    H = np.asarray(H, dtype=float)

    # 1. 检查是否为非空方阵
    if H.ndim != 2 or H.shape[0] != H.shape[1] or H.size == 0:
        raise ValueError("输入必须是非空方阵")

    # 2. 检查数据有效性
    if not np.all(np.isfinite(H)):
        raise ValueError("矩阵包含无效数值")

    # 3. 检查容差
    if not np.isfinite(tol) or tol < 0:
        raise ValueError("容差必须是非负有限数")

    # 4. 检查矩阵是否对称
    if not np.allclose(H, H.T, atol=tol, rtol=0):
        raise ValueError("矩阵必须是对称矩阵")

    # 5. 计算特征值
    H = (H + H.T) / 2
    eigenvalues = np.linalg.eigvalsh(H)

    # 6. 判断矩阵性质
    if np.all(eigenvalues > tol):
        result = "正定矩阵"

    elif np.all(eigenvalues < -tol):
        result = "负定矩阵"

    elif np.all(np.abs(eigenvalues) <= tol):
        result = "数值零矩阵"

    elif np.all(eigenvalues >= -tol):
        result = "半正定矩阵"

    elif np.all(eigenvalues <= tol):
        result = "半负定矩阵"

    else:
        result = "不定矩阵"

    return result, eigenvalues


if __name__ == "__main__":

    matrices = {
        "矩阵A": [[6, 2], [2, 8]],
        "矩阵B": [[2, 0], [0, 0]],
        "矩阵C": [[-2, 0], [0, -6]],
        "矩阵D": [[-3, 0], [0, 0]],
        "矩阵E": [[2, 0], [0, -4]],
        "矩阵F": [[0, 0], [0, 0]],
        "矩阵G": [[-1e-15, 0], [0, 4]],
    }

    print("===== 矩阵定性判断实验 =====")

    for name, H in matrices.items():

        result, eigenvalues = classify_matrix(H)

        print(f"\n{name}：")
        print(np.array(H))

        print("特征值：", eigenvalues)
        print("判断结果：", result)