from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from hessian_stability_demo import hessian
from gradient_descent_comparison import gradient_descent


# 创建实验结果目录
OUTPUT_DIR = Path(__file__).resolve().parent / "results"
OUTPUT_DIR.mkdir(exist_ok=True)


def run_experiments():

    x0 = np.array([3.0, 2.0])

    H = hessian()
    eigenvalues = np.linalg.eigvalsh(H)

    lambda_min = np.min(eigenvalues)
    lambda_max = np.max(eigenvalues)

    alpha_opt = 2 / (lambda_max + lambda_min)

    learning_rates = [
        0.01,
        0.05,
        0.10,
        0.15,
        alpha_opt,
        0.19,
        0.20,
        0.25,
        0.50
    ]

    all_history = []
    summary = []

    for alpha in learning_rates:

        x, f, iterations, status, history = (
            gradient_descent(x0, alpha)
        )

        rho = np.max(
            np.abs(1 - alpha * eigenvalues)
        )

        # 保存每一次迭代的数据
        for record in history:

            all_history.append({
                "alpha": alpha,
                **record
            })

        # 保存每组实验的最终结果
        summary.append({
            "alpha": alpha,
            "spectral_radius": rho,
            "iterations": iterations,
            "final_x1": x[0],
            "final_x2": x[1],
            "final_objective": f,
            "final_grad_norm": history[-1]["grad_norm"],
            "status": status
        })

    history_df = pd.DataFrame(all_history)
    summary_df = pd.DataFrame(summary)

    return history_df, summary_df


def plot_convergence(history_df, column, ylabel, filename):

    fig, ax = plt.subplots(figsize=(10, 6))

    for alpha, group in history_df.groupby("alpha"):

        ax.semilogy(
            group["iteration"],
            group[column].clip(lower=1e-20),
            linewidth=1.8,
            label=f"alpha={alpha:.4f}"
        )

    if column == "grad_norm":

        ax.axhline(
            y=1e-6,
            color="black",
            linestyle="--",
            linewidth=1.2,
            label="Tolerance"
        )

    ax.set_xlabel("Iteration")
    ax.set_ylabel(ylabel)

    ax.set_title(
        f"Gradient Descent: {ylabel}"
    )

    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(fontsize=9, ncol=2)

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / filename,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


def plot_spectral_radius():

    H = hessian()

    eigenvalues = np.linalg.eigvalsh(H)

    lambda_min = np.min(eigenvalues)
    lambda_max = np.max(eigenvalues)

    alpha_opt = 2 / (lambda_max + lambda_min)
    alpha_max = 2 / lambda_max

    alphas = np.linspace(0, 0.3, 500)

    radii = []

    for alpha in alphas:

        rho = np.max(
            np.abs(1 - alpha * eigenvalues)
        )

        radii.append(rho)

    fig, ax = plt.subplots(figsize=(9, 6))

    ax.plot(
        alphas,
        radii,
        color="royalblue",
        linewidth=2.5,
        label="Spectral radius"
    )

    ax.axhline(
        y=1,
        color="red",
        linestyle="--",
        label="Stability boundary"
    )

    ax.axvline(
        x=alpha_opt,
        color="green",
        linestyle="--",
        label="Optimal learning rate"
    )

    ax.axvline(
        x=alpha_max,
        color="darkorange",
        linestyle=":",
        linewidth=2,
        label="Maximum stable-rate boundary"
    )

    rho_opt = np.max(
        np.abs(1 - alpha_opt * eigenvalues)
    )

    ax.scatter(
        alpha_opt,
        rho_opt,
        color="green",
        s=80,
        zorder=5
    )

    ax.set_xlabel("Learning Rate")
    ax.set_ylabel("Spectral Radius")

    ax.set_title(
        "Learning Rate and Spectral Radius"
    )

    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend()

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "spectral_radius.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


def plot_trajectory(history_df):

    x1 = np.linspace(-1, 3.5, 300)
    x2 = np.linspace(-2.5, 2.5, 300)

    X1, X2 = np.meshgrid(x1, x2)

    Z = X1 ** 2 + 5 * X2 ** 2

    fig, ax = plt.subplots(figsize=(9, 7))

    contours = ax.contour(
        X1,
        X2,
        Z,
        levels=[0.1, 0.5, 1, 2, 5, 10, 20, 30],
        colors="gray",
        linewidths=0.8,
        alpha=0.7
    )

    ax.clabel(contours, fontsize=8)

    selected_rates = [
        0.05,
        0.10,
        1 / 6,
        0.19
    ]

    for alpha in selected_rates:

        group = history_df[
            np.isclose(history_df["alpha"], alpha)
        ]

        ax.plot(
            group["x1"],
            group["x2"],
            marker="o",
            markersize=3,
            linewidth=1.5,
            label=f"alpha={alpha:.4f}"
        )

    ax.scatter(
        3, 2,
        color="black",
        s=90,
        label="Starting point",
        zorder=5
    )

    ax.scatter(
        0, 0,
        color="red",
        marker="*",
        s=200,
        label="Global optimum",
        zorder=6
    )

    ax.set_xlabel("x1")
    ax.set_ylabel("x2")

    ax.set_title(
        "Gradient Descent Trajectories"
    )

    ax.grid(True, linestyle="--", alpha=0.3)
    ax.legend()

    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "optimization_trajectory.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


def main():

    print("===== 梯度下降科研可视化实验 =====")

    history_df, summary_df = run_experiments()

    # 保存原始实验数据
    history_df.to_csv(
        OUTPUT_DIR / "gradient_history.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # 保存汇总实验数据
    summary_df.to_csv(
        OUTPUT_DIR / "gradient_summary.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # 图1：目标函数收敛曲线
    plot_convergence(
        history_df,
        "objective",
        "Objective Value",
        "objective_convergence.png"
    )

    # 图2：梯度范数收敛曲线
    plot_convergence(
        history_df,
        "grad_norm",
        "Gradient Norm",
        "gradient_convergence.png"
    )

    # 图3：谱半径关系
    plot_spectral_radius()

    # 图4：优化轨迹
    plot_trajectory(history_df)

    print("\n===== 实验统计 =====")

    print("实验组数：", len(summary_df))
    print("原始数据行数：", len(history_df))

    print(
        "成功收敛组数：",
        (summary_df["status"] == "收敛").sum()
    )

    print(
        "达到迭代上限组数：",
        (summary_df["status"] == "达到迭代上限").sum()
    )

    print(
        "触发发散保护组数：",
        (summary_df["status"] == "发散保护").sum()
    )

    print("\n===== 文件检查 =====")

    expected_files = [
        "gradient_history.csv",
        "gradient_summary.csv",
        "objective_convergence.png",
        "gradient_convergence.png",
        "spectral_radius.png",
        "optimization_trajectory.png"
    ]

    for filename in expected_files:

        path = OUTPUT_DIR / filename

        print(
            filename,
            "生成成功：" ,
            path.is_file() and path.stat().st_size > 0
        )

    print("\n结果保存目录：")
    print(OUTPUT_DIR)


if __name__ == "__main__":
    main()