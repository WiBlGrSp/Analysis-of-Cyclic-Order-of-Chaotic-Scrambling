"""
混沌映射评估模块 (chaos_evaluate)

提供置乱表的循环分析、置换阶计算和性能测试功能
"""
import time
from collections import defaultdict

# 需要导入置乱表生成函数
from chaos_maps import generate_scramble_table

# 模块导出声明
__all__ = [
    'evaluate_cycles',
    'evaluate_avg',
    'evaluate_speed',
]


# ==============================
# 循环分析工具函数
# ==============================

def _gcd(a, b):
    """计算最大公约数（欧几里得算法）
    
    Args:
        a: 整数
        b: 整数
        
    Returns:
        int: a 和 b 的最大公约数
    """
    while b:
        a, b = b, a % b
    return a


def _lcm(a, b):
    """计算最小公倍数
    
    Args:
        a: 整数
        b: 整数
        
    Returns:
        int: a 和 b 的最小公倍数
    """
    return a * b // _gcd(a, b) if a and b else 1


def _analyze_cycles(perm):
    """分析置换的循环结构
    
    统计置换中各长度循环的数量，并计算置换阶（所有循环长度的 LCM）
    
    Args:
        perm: 置换列表，表示从 0 到 n-1 的一个排列
        
    Returns:
        tuple: (cycle_count, perm_order)
            cycle_count: dict，键为循环长度，值为该长度的循环数量
            perm_order: 置换阶，即返回初始状态所需的最小置换次数
    """
    n_size = len(perm)
    visited = [False] * n_size
    cycle_count = defaultdict(int)

    for i in range(n_size):
        if not visited[i]:
            cur_idx = i
            cycle_len = 0
            while not visited[cur_idx]:
                visited[cur_idx] = True
                cur_idx = perm[cur_idx]
                cycle_len += 1
            cycle_count[cycle_len] += 1

    perm_order = 1
    for cycle_len in cycle_count:
        perm_order = _lcm(perm_order, cycle_len)
    return cycle_count, perm_order


# ==============================
# 置乱性能测试函数
# ==============================

def evaluate_cycles(chaos_func, map_name, n_size, seed_val, mu=3.9):
    """单次置换阶测试
    
    生成置乱表并分析其循环结构，输出置换阶
    
    Args:
        chaos_func: 混沌映射函数
        map_name: 映射名称（用于输出）
        n_size: 置乱表长度
        seed_val: 初始种子值
        mu: 混沌映射控制参数（默认 3.9）
        
    Returns:
        tuple: (map_name, n_size, seed_val, perm_order)
    """
    perm = generate_scramble_table(chaos_func, n_size, mu=mu, seed=seed_val)
    _, perm_order = _analyze_cycles(perm)
    print(f"{map_name:12s} | N={n_size:4d} | 种子={seed_val:.2f} | 置换阶={perm_order:.2e}")
    return (map_name, n_size, seed_val, perm_order)


def evaluate_avg(chaos_func, map_name, n_size_list, n_seeds=50, mu=3.9):
    """平均置换阶测试
    
    在多个种子下测试不同置乱长度的平均置换阶
    
    Args:
        chaos_func: 混沌映射函数
        map_name: 映射名称（用于输出）
        n_size_list: 置乱长度列表
        n_seeds: 测试种子数量（默认 50）
        mu: 混沌映射控制参数（默认 3.9）
        
    Returns:
        list: 各置乱长度对应的平均置换阶
    """
    avg_orders = []
    print(f"\n===== 测试：{map_name} =====")
    for n_size in n_size_list:
        total_order = 0
        for s_idx in range(n_seeds):
            seed_val = 0.123 + s_idx * 0.01
            perm = generate_scramble_table(chaos_func, n_size, mu=mu, seed=seed_val)
            _, perm_order = _analyze_cycles(perm)
            total_order += perm_order
        avg_order = total_order / n_seeds
        avg_orders.append(avg_order)
        print(f"N={n_size:4d} | 平均置换阶 = {avg_order:.2e}")
    return avg_orders


def _measure_time(chaos_func, n_size, n_warmup=1000, mu=3.9, seed=None):
    """内部函数：测量单次置乱表生成时间
    
    Args:
        chaos_func: 混沌映射函数
        n_size: 置乱表长度
        n_warmup: 预热迭代次数（默认 1000）
        mu: 混沌映射控制参数（默认 3.9）
        seed: 初始种子值
        
    Returns:
        float: 生成时间（秒）
    """
    start = time.time()
    generate_scramble_table(chaos_func, n_size, n_warmup, mu, seed)
    elapsed = time.time() - start
    return elapsed


def evaluate_speed(chaos_func, map_name, n_size_list, n_seeds=50, mu=3.9):
    """置乱表生成速度测试
    
    在多个种子下测试不同置乱长度的平均生成时间
    
    Args:
        chaos_func: 混沌映射函数
        map_name: 映射名称（用于输出）
        n_size_list: 置乱长度列表
        n_seeds: 测试种子数量（默认 50）
        mu: 混沌映射控制参数（默认 3.9）
        
    Returns:
        list: 各置乱长度对应的平均生成时间（秒）
    """
    avg_times = []
    print(f"\n===== 测速：{map_name} =====")
    for n_size in n_size_list:
        total_time = 0.0
        for s_idx in range(n_seeds):
            seed_val = 0.123 + s_idx * 0.01
            total_time += _measure_time(chaos_func, n_size, mu=mu, seed=seed_val)
        avg_time = total_time / n_seeds
        avg_times.append(avg_time)
        print(f"N={n_size:4d} | 平均时间 = {avg_time:.4f}s")
    return avg_times