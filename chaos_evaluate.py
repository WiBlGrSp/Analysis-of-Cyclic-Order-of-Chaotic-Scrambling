"""
混沌映射评估模块 (chaos_evaluate)

提供置乱表的循环分析、置换阶计算和李雅普诺夫指数计算功能
"""

import math
from collections import defaultdict

# 需要导入置乱表生成函数
from chaos_maps import (
    generate_scramble_table,
    logistic_map,
    tent_map,
    sine_map,
    cubic_map,
    chebyshev_map,
    sawtooth_map,
    bernoulli_map,
)

# 模块导出声明
__all__ = [
    'evaluate_cycles',
    'evaluate_avg',
    'compute_lyapunov_exponent',
]

# 循环分析工具函数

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


# 置乱性能测试函数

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


# 李雅普诺夫指数计算函数

# 导数函数定义
def _logistic_derivative(x, mu=3.9):
    """Logistic 映射的导数
    
    df/dx = mu * (1 - 2x)
    """
    return mu * (1.0 - 2.0 * x)


def _tent_derivative(x, mu=1.9):
    """Tent 映射的导数
    
    df/dx = mu（当 x < 0.5）或 -mu（当 x > 0.5）
    在 x = 0.5 处不可导，但概率为零
    """
    return mu if x < 0.5 else -mu


def _sine_derivative(x, mu=4.0):
    """Sine 映射的导数
    
    df/dx = (mu * pi / 2) * cos(pi * x)
    """
    return mu * math.pi * math.cos(math.pi * x) / 2.0


def _cubic_derivative(x, mu=2.5):
    """Cubic 映射的导数
    
    df/dx = mu * (1 - 3x^2)
    """
    return mu * (1.0 - 3.0 * x * x)


def _chebyshev_derivative(x, n=3):
    """Chebyshev 映射的导数
    
    df/dx = -n * sin(n * arccos(x)) / sqrt(1 - x^2)
    """
    x_clamped = max(min(x, 1.0 - 1e-10), -1.0 + 1e-10)
    return -n * math.sin(n * math.acos(x_clamped)) / math.sqrt(1.0 - x_clamped * x_clamped)


def _sawtooth_derivative(x, mu=2.0):
    """Sawtooth 映射的导数
    
    df/dx = mu（几乎处处）
    """
    return mu


def _bernoulli_derivative(x, p=0.4):
    """Bernoulli 映射的导数
    
    df/dx = 1/p（当 x < p）或 1/(1-p)（当 x > p）
    """
    if x < p:
        return 1.0 / p if p != 0 else 0.0
    else:
        return 1.0 / (1.0 - p) if (1.0 - p) != 0 else 0.0


# 映射函数到导数函数的映射表
_DERIVATIVE_MAP = {
    logistic_map: _logistic_derivative,
    tent_map: _tent_derivative,
    sine_map: _sine_derivative,
    cubic_map: _cubic_derivative,
    chebyshev_map: _chebyshev_derivative,
    sawtooth_map: _sawtooth_derivative,
    bernoulli_map: _bernoulli_derivative,
}


def compute_lyapunov_exponent(chaos_func, mu=3.9, seed=0.123, n_warmup=1000, n_iterations=10000):
    """计算一维混沌映射的李雅普诺夫指数
    
    李雅普诺夫指数衡量混沌系统对初始条件的敏感性。
    正的李雅普诺夫指数表明系统是混沌的。
    
    计算方法：
        λ = (1/N) * Σ_{n=0}^{N-1} ln|f'(x_n)|
    
    Args:
        chaos_func: 混沌映射函数
        mu: 控制参数（默认 3.9）
        seed: 初始种子值（默认 0.123）
        n_warmup: 预热迭代次数，跳过暂态（默认 1000）
        n_iterations: 用于计算的迭代次数（默认 10000）
        
    Returns:
        float: 李雅普诺夫指数值
        
    Raises:
        ValueError: 如果映射函数不在支持列表中
    """
    # 获取对应的导数函数
    if chaos_func not in _DERIVATIVE_MAP:
        raise ValueError(f"不支持的混沌映射函数: {chaos_func.__name__}")
    
    deriv_func = _DERIVATIVE_MAP[chaos_func]
    
    # 预热迭代，跳过暂态
    x = seed
    for _ in range(n_warmup):
        x = chaos_func(x, mu)
    
    # 计算李雅普诺夫指数
    log_sum = 0.0
    for _ in range(n_iterations):
        x = chaos_func(x, mu)
        deriv = deriv_func(x, mu)
        log_sum += math.log(abs(deriv))
    
    lyapunov_exp = log_sum / n_iterations
    return lyapunov_exp