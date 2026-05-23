"""
混沌映射模块 (chaos_maps)

提供多种一维混沌映射函数及通用置乱表生成方法
"""
import math
import random

# 模块导出声明
__all__ = [
    'logistic_map',
    'tent_map',
    'sine_map',
    'cubic_map',
    'chebyshev_map',
    'sawtooth_map',
    'bernoulli_map',
    'generate_scramble_table',
]


# 一维混沌映射函数

def logistic_map(x, mu=3.9):
    """Logistic 映射
    
    公式: x_{n+1} = mu * x_n * (1 - x_n)
    
    Args:
        x: 当前状态值 (0, 1)
        mu: 控制参数，通常取 3.57~4.0 时处于混沌状态
        
    Returns:
        下一状态值
    """
    return mu * x * (1 - x)


def tent_map(x, mu=1.9):
    """Tent 映射（帐篷映射）
    
    公式: x_{n+1} = mu * min(x_n, 1 - x_n)
    
    Args:
        x: 当前状态值 (0, 1)
        mu: 控制参数，mu > 1 时产生混沌
        
    Returns:
        下一状态值
    """
    return mu * x if x < 0.5 else mu * (1.0 - x)


def sine_map(x, mu=4.0):
    """Sine 映射（正弦映射）
    
    公式: x_{n+1} = (mu / 2) * sin(pi * x_n)
    
    Args:
        x: 当前状态值 (0, 1)
        mu: 控制参数，通常取 4.0
        
    Returns:
        下一状态值
    """
    return mu * math.sin(math.pi * x) / 2.0


def cubic_map(x, mu=2.5):
    """Cubic 映射（三次映射）
    
    公式: x_{n+1} = mu * x_n * (1 - x_n^2)
    
    Args:
        x: 当前状态值
        mu: 控制参数
        
    Returns:
        下一状态值
    """
    return mu * x * (1.0 - x * x)


def chebyshev_map(x, n=3):
    """Chebyshev 映射（切比雪夫映射）
    
    公式: x_{n+1} = cos(n * arccos(x_n))
    
    Args:
        x: 当前状态值 [-1, 1]
        n: 多项式阶数
        
    Returns:
        下一状态值
    """
    x = max(min(x, 1.0), -1.0)
    return math.cos(n * math.acos(x))


def sawtooth_map(x, mu=2.0):
    """Sawtooth 映射（锯齿映射）
    
    公式: x_{n+1} = (mu * x_n) mod 1
    
    Args:
        x: 当前状态值 [0, 1)
        mu: 控制参数，无理数时具有良好的混沌特性
        
    Returns:
        下一状态值
    """
    return math.fmod(mu * x, 1.0)


def bernoulli_map(x, p=0.4):
    """Bernoulli 映射（伯努利移位映射）
    
    分段线性映射，具有混沌特性
    
    Args:
        x: 当前状态值 [0, 1)
        p: 分段点参数
        
    Returns:
        下一状态值
    """
    if x < p:
        return x / p if p != 0 else 0.0
    else:
        return (x - p) / (1.0 - p) if (1.0 - p) != 0 else 0.0


# 置乱表生成函数

def generate_scramble_table(chaos_func, n_size, n_warmup=1000, mu=3.9, seed=None):
    """基于混沌映射生成置乱表
    
    通过混沌映射生成伪随机序列，然后根据序列值排序得到置换索引
    
    Args:
        chaos_func: 混沌映射函数，签名为 func(x, mu) -> float
        n_size: 置乱表长度（置换规模）
        n_warmup: 预热迭代次数，用于跳过暂态过程（默认 1000）
        mu: 混沌映射的控制参数（默认 3.9）
        seed: 初始种子值，为 None 时随机生成
        
    Returns:
        list: 置乱表列表，包含 0 到 n_size-1 的随机排列
    """
    if seed is None:
        seed = random.random()
    x = seed

    # 预热迭代：跳过暂态，进入混沌吸引子
    for _ in range(n_warmup):
        x = chaos_func(x, mu)

    # 生成 n_size 个混沌序列值
    seq = []
    for _ in range(n_size):
        x = chaos_func(x, mu)
        seq.append(x)

    # 根据序列值排序，提取原始索引作为置乱表
    indexed = sorted((val, i) for i, val in enumerate(seq))
    return [idx for val, idx in indexed]