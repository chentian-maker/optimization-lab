
import numpy as np
import pandas as pd


# ==========================================
# 1. 定义目标函数
# ==========================================

def objective(x):
    return (
        x[0]**2
        + 3 * x[1]**2
        + 2 * x[0] * x[1]
    )


# ==========================================
# 2. 解析梯度
# ==========================================

def analytical_gradient(x):
    return np.array([
        2 * x[0] + 2 * x[1],
        6 * x[1] + 2 * x[0]
    ], dtype=float)


# ==========================================
# 3. 前向差分
# ==========================================

def forward_gradient(x, h):
    grad = np.zeros_like(x, dtype=float)

    for i in range(len(x)):
        x_new = x.copy()
        x_new[i] += h

        grad[i] = (
            objective(x_new) - objective(x)
        ) / h

    return grad


# ==========================================
# 4. 中心差分
# ==========================================

def central_gradient(x, h):
    grad = np.zeros_like(x, dtype=float)

    for i in range(len(x)):
        x_plus = x.copy()
        x_minus = x.copy()

        x_plus[i] += h
        x_minus[i] -= h

        grad[i] = (
            objective(x_plus) - objective(x_minus)
        ) / (2 * h)

    return grad


# ==========================================
# 5. 误差评价
# ==========================================

def calculate_error(numerical_grad, true_grad):

    # L2 绝对误差
    absolute_error = np.linalg.norm(
        numerical_grad - true_grad
    )

    # 相对误差
    relative_error = (
        absolute_error / np.linalg.norm(true_grad)
    )

    return absolute_error, relative_error


# ==========================================
# 6. 实验设置
# ==========================================

x = np.array([1.0, 2.0])

step_sizes = [
    1e-2,
    1e-4,
    1e-6,
    1e-8,
    1e-10
]

true_grad = analytical_gradient(x)

results = []


# ==========================================
# 7. 执行梯度验证实验
# ==========================================

print("===== 梯度计算综合实验 =====")

print("\n实验点：", x)
print("目标函数值：", objective(x))
print("解析梯度：", true_grad)

methods = {
    "Forward Difference": forward_gradient,
    "Central Difference": central_gradient
}

for h in step_sizes:

    for method_name, method in methods.items():

        numerical_grad = method(x, h)

        absolute_error, relative_error = (
            calculate_error(
                numerical_grad,
                true_grad
            )
        )

        results.append({
            "Method": method_name,
            "Step_Size": h,
            "Gradient_X1": numerical_grad[0],
            "Gradient_X2": numerical_grad[1],
            "Absolute_Error": absolute_error,
            "Relative_Error": relative_error
        })


# ==========================================
# 8. 输出实验结果
# ==========================================

df = pd.DataFrame(results)

print("\n===== 实验结果 =====")

print(
    df.to_string(
        index=False,
        float_format=lambda value: f"{value:.8e}"
    )
)


# ==========================================
# 9. 自动检查
# ==========================================

best_forward = df[
    df["Method"] == "Forward Difference"
]["Absolute_Error"].min()

best_central = df[
    df["Method"] == "Central Difference"
]["Absolute_Error"].min()

print("\n===== 误差统计 =====")

print("前向差分最小误差：", best_forward)
print("中心差分最小误差：", best_central)

assert np.all(np.isfinite(df["Absolute_Error"]))
assert np.all(df["Absolute_Error"] >= 0)

print("\n实验数据检查：PASS")


# ==========================================
# 10. 保存 CSV
# ==========================================

output_file = "gradient_validation_results.csv"

df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\n实验结果已保存：", output_file)
