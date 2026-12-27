import numpy as np


# 1. Sphere目标函数
def sphere(x):

    x = np.asarray(x, dtype=float)

    return np.sum(x ** 2)


# 2. Sphere梯度
def sphere_gradient(x):

    x = np.asarray(x, dtype=float)

    return 2 * x


# 3. Sphere Hessian矩阵
def sphere_hessian(x):

    x = np.asarray(x, dtype=float)

    return 2 * np.eye(len(x))


# 4. 二维Rosenbrock目标函数
def rosenbrock(x):

    x1, x2 = x

    return (1 - x1) ** 2 + 100 * (x2 - x1 ** 2) ** 2


# 5. Rosenbrock梯度
def rosenbrock_gradient(x):

    x1, x2 = x

    grad_x1 = (
        2 * (x1 - 1)
        - 400 * x1 * (x2 - x1 ** 2)
    )

    grad_x2 = 200 * (x2 - x1 ** 2)

    return np.array([grad_x1, grad_x2])


# 6. Rosenbrock Hessian矩阵
def rosenbrock_hessian(x):

    x1, x2 = x

    return np.array([
        [1200 * x1 ** 2 - 400 * x2 + 2, -400 * x1],
        [-400 * x1, 200]
    ])


# 7. 测试函数分析
def analyze_function(name, func, gradient, hessian, x):

    H = hessian(x)

    eigenvalues = np.linalg.eigvalsh(H)

    condition_number = np.linalg.cond(H)

    print(f"\n===== {name} =====")

    print("当前点：", x)

    print("目标函数值：", func(x))

    print("梯度：", gradient(x))

    print("Hessian矩阵：")
    print(H)

    print("Hessian特征值：", eigenvalues)

    print("Hessian条件数：", condition_number)

    print("是否正定：", np.all(eigenvalues > 0))


if __name__ == "__main__":

    analyze_function(
        "Sphere",
        sphere,
        sphere_gradient,
        sphere_hessian,
        np.array([0.0, 0.0])
    )

    analyze_function(
        "Rosenbrock",
        rosenbrock,
        rosenbrock_gradient,
        rosenbrock_hessian,
        np.array([1.0, 1.0])
    )

    print("\n===== 非最优点测试 =====")

    x = np.array([-1.2, 1.0])

    print("测试点：", x)

    print("Sphere函数值：", sphere(x))

    print("Sphere梯度：", sphere_gradient(x))

    print("Rosenbrock函数值：", rosenbrock(x))

    print("Rosenbrock梯度：", rosenbrock_gradient(x))