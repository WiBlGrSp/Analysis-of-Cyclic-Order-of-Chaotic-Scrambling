# Analysis-of-Cyclic-Order-of-Chaotic-Scrambling
混沌置乱的循环阶分析_密码学实验作业

# 混沌映射置乱性能评估系统

## 项目简介

本项目实现了多种一维混沌映射的置乱性能评估系统，用于研究不同混沌映射在置乱效果方面的表现。通过计算置换阶和李雅普诺夫指数等指标，系统提供了对混沌置乱性能的量化评估。

## 日期

2026年5月23日

## 目录结构

```
密码学大作业/
├── main.py                    # 主程序入口
├── chaos_maps.py              # 混沌映射模块
├── chaos_evaluate.py          # 置乱性能评估模块
├── chaos_plot.py              # 结果可视化模块
├── chaos_output.py            # 结果输出模块
├── README.md                  # 项目说明文档
├── .gitignore                 # Git忽略配置
└── outputs/                   # 输出目录（自动生成）
    ├── performance_results.txt    # 各混沌映射在不同置乱长度下的平均置换阶数据
    ├── lyapunov_results.txt       # 各混沌映射的李雅普诺夫指数（按指数值降序排列）
    ├── single_cycle_results.txt   # 各混沌映射的单次置换阶测试结果（N=100）
    ├── performance.png            # 平均置换阶随置乱长度N变化的对比曲线图
    └── lyapunov_plot.png          # 各混沌映射李雅普诺夫指数的对比柱状图
```

## 模块功能

### chaos_maps.py - 混沌映射模块
- 提供7种一维混沌映射函数：
  - Logistic 映射
  - Tent 映射（帐篷映射）
  - Sine 映射（正弦映射）
  - Cubic 映射（三次映射）
  - Chebyshev 映射（切比雪夫映射）
  - Sawtooth 映射（锯齿映射）
  - Bernoulli 映射（伯努利移位映射）
- 核心函数：`generate_scramble_table()` - 基于混沌映射生成置乱表

### chaos_evaluate.py - 置乱性能评估模块
- 提供置乱表的循环分析和性能评估：
  - `evaluate_cycles()` - 单次置换阶测试
  - `evaluate_avg()` - 平均置换阶测试（50个初始种子）
  - `compute_lyapunov_exponent()` - 李雅普诺夫指数计算

### chaos_plot.py - 可视化模块
- 提供实验结果的可视化功能：
  - `plot_results()` - 绘制混沌映射置乱性能对比图
  - `plot_lyapunov_bar()` - 绘制李雅普诺夫指数柱状图

### chaos_output.py - 结果输出模块
- 将测试结果输出为文本表格：
  - `output_results_to_file()` - 输出平均置换阶结果
  - `output_lyapunov_to_file()` - 输出李雅普诺夫指数
  - `output_single_cycles_to_file()` - 输出单次循环阶结果

## 使用方法

```bash
# 运行主程序
python main.py
```

程序将自动执行以下实验流程：
1. 单次置换阶测试（N=100）
2. 平均置换阶测试（N=[10, 50, 100, 200, 300, 400, 500]）
3. 李雅普诺夫指数计算
4. 生成可视化图表和表格报告

## 实验输出

| 文件 | 内容 |
|------|------|
| `outputs/performance_results.txt` | 各映射在不同置乱长度下的平均置换阶 |
| `outputs/lyapunov_results.txt` | 各映射的李雅普诺夫指数（降序排列） |
| `outputs/single_cycle_results.txt` | 各映射单次置换阶测试结果 |
| `outputs/performance.png` | 平均置换阶随置乱长度变化的曲线图 |
| `outputs/lyapunov_plot.png` | 李雅普诺夫指数对比柱状图 |

## 评估指标

### 置换阶
衡量置乱效果的关键指标，表示返回初始状态所需的最小置换次数。值越大表示置乱效果越好。

### 李雅普诺夫指数
衡量混沌系统对初始条件的敏感性。正的李雅普诺夫指数表明系统处于混沌状态。

## 技术特点

1. **多种混沌映射对比**：同时实现并对比7种经典混沌映射的置乱性能
2. **统计可靠性**：使用50个不同初始种子进行测试，计算平均置换阶
3. **参数优化**：Sawtooth映射使用无理数μ=√2作为控制参数，避免周期行为
4. **综合评估**：结合置换阶和李雅普诺夫指数进行全面评估
5. **自动化流程**：一键执行所有测试并自动生成报告

## 依赖环境

- Python 3.10
- matplotlib
- 其他依赖：math, random, collections, os