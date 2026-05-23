"""
主程序：混沌映射置乱性能评估 (main)

功能：
    1. 单次置换阶测试
    2. 平均置换阶测试及绘图
    3. 置乱表生成速度对比及绘图
    4. 李雅普诺夫指数计算及绘图
    5. 结果表格输出
"""

# 显式导入所需函数（推荐做法，避免命名冲突）
from chaos_plot import plot_results, plot_lyapunov_bar
from chaos_maps import (
    logistic_map, tent_map, sine_map, cubic_map,
    chebyshev_map, sawtooth_map, bernoulli_map,
    compute_lyapunov_exponent
)
from chaos_evaluate import evaluate_cycles, evaluate_avg, evaluate_speed
from chaos_output import output_results_to_file, output_lyapunov_to_file, output_single_cycles_to_file, output_single_cycles_to_file


# ==============================
# 主程序入口
# ==============================
if __name__ == "__main__":
    # 混沌映射配置列表
    import math
    chaos_mappings = [
        (logistic_map,    "Logistic",    3.9),
        (tent_map,        "Tent",        1.9),
        (sine_map,        "Sine",        4.0),
        (cubic_map,       "Cubic",       2.5),
        (chebyshev_map,   "Chebyshev",   3.0),
        (sawtooth_map,    "Sawtooth",    math.sqrt(2)),  # 使用无理数 √2
        (bernoulli_map,   "Bernoulli",   0.4),
    ]

    # 1. 单次置换阶测试
    print("===== 单次置换阶测试 =====")
    cycle_results = []
    for chaos_func, map_name, mu_val in chaos_mappings:
        result = evaluate_cycles(chaos_func, map_name, n_size=100, seed_val=0.123, mu=mu_val)
        cycle_results.append(result)
    
    # 输出单次循环阶结果到文件
    output_single_cycles_to_file(cycle_results, output_dir="outputs")

    # 2. 平均置换阶 + 绘图 + 输出表格
    n_size_list = [10, 50, 100, 200, 300, 400, 500]
    perf_results = {}
    
    for chaos_func, map_name, mu_val in chaos_mappings:
        perf_results[map_name] = evaluate_avg(chaos_func, map_name, n_size_list, mu=mu_val)
    
    plot_results(n_size_list, perf_results,
                 x_label="置乱长度 N",
                 y_label="平均置换阶",
                 title="一维混沌映射置乱性能对比",
                 save_path="outputs/performance.png")
    
    # 输出平均置换阶表格（仅 txt 格式）
    output_results_to_file(perf_results, n_size_list, 
                          output_dir="outputs", 
                          filename="performance_results",
                          formats=["txt"],
                          title="平均置换阶测试结果")

    # 3. 速度对比 + 绘图 + 输出表格
    speed_results = {}
    for chaos_func, map_name, mu_val in chaos_mappings:
        speed_results[map_name] = evaluate_speed(chaos_func, map_name, n_size_list, mu=mu_val)
    
    plot_results(n_size_list, speed_results,
                 x_label="置乱长度 N",
                 y_label="生成时间 (秒)",
                 title="置乱表生成速度对比",
                 save_path="outputs/speed.png")
    
    # 输出速度测试表格（仅 txt 格式）
    output_results_to_file(speed_results, n_size_list,
                          output_dir="outputs",
                          filename="speed_results",
                          formats=["txt"],
                          title="置乱表生成速度测试结果")

    # 4. 李雅普诺夫指数计算 + 绘图 + 输出表格
    print("\n===== 李雅普诺夫指数计算 =====")
    lyapunov_results = {}
    for chaos_func, map_name, mu_val in chaos_mappings:
        le = compute_lyapunov_exponent(chaos_func, mu=mu_val)
        lyapunov_results[map_name] = le
        print(f"{map_name:12s} | 李雅普诺夫指数 = {le:.4f}")
    
    plot_lyapunov_bar(lyapunov_results, save_path="outputs/lyapunov_plot.png")
    
    # 输出李雅普诺夫指数表格
    output_lyapunov_to_file(lyapunov_results, output_dir="outputs")