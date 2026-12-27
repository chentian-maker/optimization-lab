import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# 1. 创建实验结果目录
result_dir = Path("results")
result_dir.mkdir(exist_ok=True)


# 2. 设置真实解
x_true = np.array([1.0, 1.0])


# 3. 设置输入扰动
delta_b = np.array([0.0, 1e-8])


# 4. 设置实验参数
epsilon_values = np.logspace(-1, -10, 10)


# 5. 保存实验数据
records = []


# 6. 开始实验
for epsilon in epsilon_values:

    # 构建矩阵
    A = np.array([
        [1.0, 1.0],
        [1.0, 1.0 + epsilon]
    ])

    # 构建右端项
    b = A @ x_true

    # 加入扰动
    b_perturbed = b + delta_b

    # 求解扰动后的方程组
    x_perturbed = np.linalg.solve(
        A,
        b_perturbed
    )

    # 计算矩阵的秩
    rank = np.linalg.matrix_rank(A)

    # 计算行列式
    determinant = np.linalg.det(A)

    # 计算条件数
    condition_number = np.linalg.cond(A)

    # 计算输入相对误差
    input_error = (
        np.linalg.norm(delta_b)
        / np.linalg.norm(b)
    )

    # 计算输出相对误差
    output_error = (
        np.linalg.norm(x_perturbed - x_true)
        / np.linalg.norm(x_true)
    )

    # 计算误差放大倍数
    amplification = output_error / input_error

    # 理论误差上界
    error_bound = condition_number * input_error

    # 保存本次实验结果
    records.append({
        "Epsilon": epsilon,
        "Rank": rank,
        "Determinant": determinant,
        "Condition_Number": condition_number,
        "Input_Error": input_error,
        "Output_Error": output_error,
        "Amplification": amplification,
        "Error_Bound": error_bound
    })


# 7. 转换为DataFrame
df = pd.DataFrame(records)


print("===== 条件数与误差放大实验 =====")

print(
    df.to_string(
        index=False,
        float_format=lambda x: f"{x:.4e}"
    )
)


# 8. 保存CSV文件
df.to_csv(
    result_dir / "condition_number_results.csv",
    index=False
)


# 9. 创建可视化图表
fig, axes = plt.subplots(
    1, 2,
    figsize=(13, 5)
)


# 图1：条件数与误差放大倍数
axes[0].loglog(
    df["Condition_Number"],
    df["Amplification"],
    "o-",
    label="Actual amplification"
)

axes[0].loglog(
    df["Condition_Number"],
    df["Condition_Number"],
    "--",
    label="Condition number bound"
)

axes[0].set_xlabel("Condition Number")
axes[0].set_ylabel("Amplification Factor")
axes[0].set_title("Error Amplification")
axes[0].grid(True, which="both", alpha=0.3)
axes[0].legend()


# 图2：输入误差与输出误差
axes[1].loglog(
    df["Condition_Number"],
    df["Input_Error"],
    "o-",
    label="Input error"
)

axes[1].loglog(
    df["Condition_Number"],
    df["Output_Error"],
    "s-",
    label="Output error"
)

axes[1].loglog(
    df["Condition_Number"],
    df["Error_Bound"],
    "--",
    label="Theoretical bound"
)

axes[1].set_xlabel("Condition Number")
axes[1].set_ylabel("Relative Error")
axes[1].set_title("Numerical Sensitivity")
axes[1].grid(True, which="both", alpha=0.3)
axes[1].legend()


plt.tight_layout()

plt.savefig(
    result_dir / "condition_number_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# 10. 输出实验总结
print("\n===== 实验总结 =====")

print("实验次数：", len(df))

print("矩阵是否全部满秩：",
      (df["Rank"] == 2).all())

print("最大条件数：",
      df["Condition_Number"].max())

print("最大输出相对误差：",
      df["Output_Error"].max())

print("最大误差放大倍数：",
      df["Amplification"].max())

print("实验结果已保存。")