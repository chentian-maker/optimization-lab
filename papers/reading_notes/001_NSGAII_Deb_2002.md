\# Paper 001 - NSGA-II



\## 1. 基本信息



\- Title: A Fast and Elitist Multiobjective Genetic Algorithm: NSGA-II

\- Authors: K. Deb, A. Pratap, S. Agarwal, T. Meyarivan

\- Year: 2002

\- Journal: IEEE Transactions on Evolutionary Computation

\- Volume: 6

\- Issue: 2

\- Pages: 182-197

\- DOI: 10.1109/4235.996017

\- Link: https://doi.org/10.1109/4235.996017

\- Reading date: 2026-12-27

\- Reading status: Guided preliminary review



\## 2. 研究背景



多目标优化问题包含多个可能相互冲突的目标。

需要同时考虑解集的收敛性和多样性。



\## 3. 研究问题



1\. 非支配排序计算复杂度较高。

2\. 优秀个体可能在进化过程中丢失。

3\. 适应度共享机制需要额外参数。



\## 4. 核心贡献



1\. 快速非支配排序。

2\. 精英保留机制。

3\. 拥挤距离机制。

4\. 约束支配机制。



\## 5. 算法流程



1\. 初始化种群。

2\. 评价目标函数。

3\. 非支配排序。

4\. 计算拥挤距离。

5\. 锦标赛选择。

6\. 交叉与变异。

7\. 合并父代和子代。

8\. 环境选择。

9\. 重复迭代直至达到停止条件。



\## 6. 时间复杂度



传统非支配排序复杂度：O(MN^3)



经典快速非支配排序复杂度：O(MN^2)



M为目标数量，N为种群数量。



\## 7. 原论文实验



对比算法包括PAES和SPEA。



原论文在多数所测试的问题中报告了较好的

收敛性及解集分布表现。



具体参数、指标定义和实验表格待精读核验。



\## 8. 本人已有实现



\- Population

\- Tournament Selection

\- SBX Crossover

\- Polynomial Mutation

\- Fast Non-dominated Sorting

\- Crowding Distance

\- Environmental Selection

\- NSGA-II Experiment Runner



\## 9. 本人初步实验



Experiment date: 2026-12-27



Population size: 100

Decision variables: 30

Generations: 30

Seed: 42

NFE: 3100



ZDT1 final first-front size: 46

ZDT2 final first-front size: 19



当前实验属于初步实现验证。

尚未完成原论文严格复现和统计比较。



\## 10. 待研究问题



1\. 固定交叉变异参数的适应性。

2\. 拥挤距离对复杂前沿的适用性。

3\. 高维目标环境中的选择压力。

4\. 约束问题中的可行性与多样性平衡。



\## 11. 候选研究假设



H1: 基于种群状态的自适应变异策略

可能改善部分问题的收敛性能。



H2: 改进局部密度估计机制

可能改善部分复杂前沿的覆盖能力。



以上假设尚未经过文献查新与实验验证。



\## 12. 后续任务



\- 阅读原论文完整算法章节。

\- 核对原始算法参数。

\- 完成拥挤距离专项实验。

\- 增加不同随机种子的重复实验。

\- 使用HV和IGD评价算法。

\- 与pymoo进行公平对照。

\- 设计消融实验。

