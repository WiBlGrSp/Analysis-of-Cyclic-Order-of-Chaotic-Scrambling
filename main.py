
"""
主程序：混沌映射置乱性能评估

功能：
    1. 单次置换阶测试
    2. 平均置换阶测试及绘图
    3. 置乱表生成速度对比及绘图
"""
import pandas as pd

# 显式导入所需函数
from plot import plot_results
from scramble import (
    logistic_map, tent_map, sine_map, cubic_map,
    chebyshev_map, sawtooth_map, bernoulli_map
)
from evaluate import evaluate_cycles, evaluate_avg, evaluate_speed


# ==============================
# 主程序入口
# ==============================
if __name__ == "__main__":
    mappings = [
        (logistic_map,    "Logistic",    3.9),
        (tent_map,        "Tent",        1.9),
        (sine_map,        "Sine",        4.0),
        (cubic_map,       "Cubic",       2.5),
        (chebyshev_map,   "Chebyshev",   3.0),
        (sawtooth_map,    "Sawtooth",    2.0),
        (bernoulli_map,   "Bernoulli",   0.4),
    ]

    # 1. 单次置换阶测试
    print("===== 单次置换阶测试 =====")
    for func, name, mu in mappings:
        evaluate_cycles(func, name, N=100, seed=0.123, mu=mu)

    # 2. 平均置换阶 + 绘图
    N_list = [10, 50, 100, 200, 300, 400, 500]
    results = {}
    for func, name, mu in mappings:
        results[name] = evaluate_avg(func, name, N_list, mu=mu)
    plot_results(N_list, results,
                 x_label="置乱长度 N",
                 y_label="平均置换阶",
                 title="一维混沌映射置乱性能对比",
                 save_path="chaos_performance.png")

    # 3. 速度对比 + 绘图
    speed_results = {}
    for func, name, mu in mappings:
        speed_results[name] = evaluate_speed(func, name, N_list, mu=mu)
    plot_results(N_list, speed_results,
                 x_label="置乱长度 N",
                 y_label="生成时间 (秒)",
                 title="置乱表生成速度对比",
                 save_path="chaos_speed.png")