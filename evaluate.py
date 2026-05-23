"""
置乱性能评估模块

提供置乱表的循环分析、置换阶计算和性能测试功能
"""
import time
from collections import defaultdict

# 需要导入置乱表生成函数
from scramble import generate_scramble_table


# ==============================
# 循环分析工具函数
# ==============================

def gcd(a, b):
    """计算最大公约数（欧几里得算法）
    
    Args:
        a: 整数
        b: 整数
        
    Returns:
        a 和 b 的最大公约数
    """
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    """计算最小公倍数
    
    Args:
        a: 整数
        b: 整数
        
    Returns:
        a 和 b 的最小公倍数
    """
    return a * b // gcd(a, b) if a and b else 1


def analyze_cycles(perm):
    """分析置换的循环结构
    
    统计置换中各长度循环的数量，并计算置换阶（所有循环长度的 LCM）
    
    Args:
        perm: 置换列表，表示从 0 到 n-1 的一个排列
        
    Returns:
        tuple: (cycle_count, order)
            cycle_count: dict，键为循环长度，值为该长度的循环数量
            order: 置换阶，即返回初始状态所需的最小置换次数
    """
    n = len(perm)
    visited = [False] * n
    cycle_count = defaultdict(int)

    for i in range(n):
        if not visited[i]:
            cur = i
            length = 0
            while not visited[cur]:
                visited[cur] = True
                cur = perm[cur]
                length += 1
            cycle_count[length] += 1

    order = 1
    for cycle_len in cycle_count:
        order = lcm(order, cycle_len)
    return cycle_count, order


# ==============================
# 置乱性能测试函数
# ==============================

def evaluate_cycles(chaos_func, name, N, seed, mu=3.9):
    """单次置换阶测试
    
    生成置乱表并分析其循环结构，输出置换阶
    
    Args:
        chaos_func: 混沌映射函数
        name: 映射名称（用于输出）
        N: 置乱表长度
        seed: 初始种子值
        mu: 混沌映射控制参数（默认 3.9）
    """
    perm = generate_scramble_table(chaos_func, N, mu=mu, seed=seed)
    _, order = analyze_cycles(perm)
    print(f"{name:12s} | N={N:4d} | 种子={seed:.2f} | 置换阶={order:.2e}")


def evaluate_avg(chaos_func, name, N_list, seeds=10, mu=3.9):
    """平均置换阶测试
    
    在多个种子下测试不同 N 的平均置换阶
    
    Args:
        chaos_func: 混沌映射函数
        name: 映射名称（用于输出）
        N_list: 置乱长度列表
        seeds: 测试种子数量（默认 10）
        mu: 混沌映射控制参数（默认 3.9）
        
    Returns:
        list: 各 N 对应的平均置换阶
    """
    avg_orders = []
    print(f"\n===== 测试：{name} =====")
    for N in N_list:
        total_order = 0
        for s in range(seeds):
            seed = 0.123 + s * 0.01
            perm = generate_scramble_table(chaos_func, N, mu=mu, seed=seed)
            _, order = analyze_cycles(perm)
            total_order += order
        avg = total_order / seeds
        avg_orders.append(avg)
        print(f"N={N:4d} | 平均置换阶 = {avg:.2e}")
    return avg_orders


def _measure_time(chaos_func, N, M=1000, mu=3.9, seed=None):
    """内部函数：测量单次置乱表生成时间
    
    Args:
        chaos_func: 混沌映射函数
        N: 置乱表长度
        M: 预热迭代次数（默认 1000）
        mu: 混沌映射控制参数（默认 3.9）
        seed: 初始种子值
        
    Returns:
        float: 生成时间（秒）
    """
    start = time.time()
    generate_scramble_table(chaos_func, N, M, mu, seed)
    return time.time() - start


def evaluate_speed(chaos_func, name, N_list, seeds=10, mu=3.9):
    """置乱表生成速度测试
    
    在多个种子下测试不同 N 的平均生成时间
    
    Args:
        chaos_func: 混沌映射函数
        name: 映射名称（用于输出）
        N_list: 置乱长度列表
        seeds: 测试种子数量（默认 10）
        mu: 混沌映射控制参数（默认 3.9）
        
    Returns:
        list: 各 N 对应的平均生成时间（秒）
    """
    avg_times = []
    print(f"\n===== 测速：{name} =====")
    for N in N_list:
        total = 0
        for s in range(seeds):
            seed = 0.123 + s * 0.01
            total += _measure_time(chaos_func, N, mu=mu, seed=seed)
        avg = total / seeds
        avg_times.append(avg)
        print(f"N={N:4d} | 平均时间 = {avg:.4f}s")
    return avg_times