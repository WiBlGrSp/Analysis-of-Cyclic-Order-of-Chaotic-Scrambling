"""
混沌映射结果输出模块 (chaos_output)

提供测试结果的表格输出功能
"""
import os

# 常用列宽度配置
_NAME_WIDTH = 12
_VALUE_WIDTH = 15


# 表格输出函数

def output_results_to_file(results_dict, n_size_list, output_dir="outputs", 
                           filename="results", title="测试结果"):
    """输出测试结果到文件
    
    Args:
        results_dict: dict，键为映射名称，值为结果列表
        n_size_list: 置乱长度列表
        output_dir: 输出目录
        filename: 文件名
        title: 表格标题
    """
    os.makedirs(output_dir, exist_ok=True)
    
    with open(os.path.join(output_dir, f"{filename}.txt"), 'w', encoding='utf-8') as f:
        # 写标题
        f.write(f"【{title}】\n\n")
        
        # 写表头（左对齐）
        header_line = "置乱长度".ljust(_NAME_WIDTH)
        for map_name in results_dict.keys():
            header_line += "|" + map_name.ljust(_NAME_WIDTH)
        f.write(header_line + "\n")
        
        # 写分隔线
        f.write("-" * (_NAME_WIDTH + len(results_dict) * (_NAME_WIDTH + 1)) + "\n")
        
        # 写数据行
        for n_size in n_size_list:
            row_line = str(n_size).ljust(_NAME_WIDTH)
            for map_name in results_dict.keys():
                val = results_dict[map_name][n_size_list.index(n_size)]
                if isinstance(val, float):
                    if abs(val) >= 1000:
                        row_line += "|" + f"{val:.2e}".rjust(_NAME_WIDTH)
                    else:
                        row_line += "|" + f"{val:.4f}".rjust(_NAME_WIDTH)
                else:
                    row_line += "|" + str(val).rjust(_NAME_WIDTH)
            f.write(row_line + "\n")


def output_lyapunov_to_file(lyapunov_dict, output_dir="outputs", 
                             filename="lyapunov_results"):
    """输出李雅普诺夫指数到文件
    
    Args:
        lyapunov_dict: dict，键为映射名称，值为李雅普诺夫指数
        output_dir: 输出目录
        filename: 文件名
    """
    os.makedirs(output_dir, exist_ok=True)
    
    with open(os.path.join(output_dir, f"{filename}.txt"), 'w', encoding='utf-8') as f:
        # 写标题
        f.write("【李雅普诺夫指数计算结果】\n\n")
        
        # 写表头
        f.write(f"{'映射名称':<{_NAME_WIDTH}}|{'李雅普诺夫指数':<{_VALUE_WIDTH}}\n")
        
        # 写分隔线
        f.write("-" * (_NAME_WIDTH + 1 + _VALUE_WIDTH) + "\n")
        
        # 写数据（排序输出）
        for name, value in sorted(lyapunov_dict.items(), key=lambda x: x[1], reverse=True):
            f.write(f"{name:<{_NAME_WIDTH}}|{value:>{_VALUE_WIDTH}.6f}\n")

def output_single_cycles_to_file(cycle_results, output_dir="outputs", 
                                   filename="single_cycle_results"):
    """输出单次循环阶测试结果到文件
    
    Args:
        cycle_results: list of tuples，每个元组包含 (map_name, n_size, seed_val, perm_order)
        output_dir: 输出目录
        filename: 文件名
    """
    os.makedirs(output_dir, exist_ok=True)
    
    with open(os.path.join(output_dir, f"{filename}.txt"), 'w', encoding='utf-8') as f:
        # 写标题
        f.write("【单次置换阶测试结果】\n\n")
        
        # 写表头
        f.write(f"{'映射名称':<{_NAME_WIDTH}}|{'置乱长度':^8}|{'种子值':^8}|{'置换阶':>{_VALUE_WIDTH}}\n")
        
        # 写分隔线
        f.write("-" * (_NAME_WIDTH + 1 + 8 + 1 + 8 + 1 + _VALUE_WIDTH) + "\n")
        
        # 写数据
        for map_name, n_size, seed_val, perm_order in cycle_results:
            f.write(f"{map_name:<{_NAME_WIDTH}}|{n_size:^8}|{seed_val:^8.2f}|{perm_order:>{_VALUE_WIDTH}.2e}\n")


# 模块导出声明
__all__ = [
    'output_results_to_file',
    'output_lyapunov_to_file',
    'output_single_cycles_to_file',
]