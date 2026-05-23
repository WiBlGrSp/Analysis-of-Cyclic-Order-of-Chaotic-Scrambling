"""
混沌映射绘图模块 (chaos_plot)

提供混沌映射实验结果的可视化功能
"""
import os
import matplotlib
matplotlib.use('Agg')  # 使用非交互式后端，避免弹出窗口
import matplotlib.pyplot as plt

# 模块导出声明
__all__ = [
    'plot_results',
    'plot_lyapunov_bar',
]


# ==============================
# 通用绘图函数
# ==============================

def plot_results(x_data, y_results, save_path="chaos_plot.png",
                 x_label="N", y_label="Value", title="Chaos Comparison",
                 x_log=True, y_log=True, y_lim=None):
    """绘制混沌映射置乱性能对比图
    
    支持多曲线对比，自动循环使用不同样式和颜色
    
    Args:
        x_data: x 轴数据列表（置乱长度）
        y_results: dict，键为映射名称，值为对应的 y 轴数据列表
        save_path: 图片保存路径（默认 "chaos_plot.png"）
        x_label: x 轴标签（默认 "N"）
        y_label: y 轴标签（默认 "Value"）
        title: 图表标题（默认 "Chaos Comparison"）
        x_log: 是否使用对数 x 轴（默认 True）
        y_log: 是否使用对数 y 轴（默认 True）
        y_lim: y 轴范围，元组 (min, max)，为 None 时自动计算（默认 None）
    """
    # 设置中文字体支持
    plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
    plt.rcParams["axes.unicode_minus"] = False

    # 增大图表尺寸，提高可读性
    plt.figure(figsize=(12, 7))

    # 预设样式：使用更鲜明的颜色和不同的线型
    colors = [
        '#E63946', '#1D3557', '#457B9D', '#2A9D8F', 
        '#E9C46A', '#F4A261', '#264653', '#9B5DE5',
        '#00BBF9', '#FF006E', '#8338EC', '#FB5607'
    ]
    linestyles = ['-', '--', '-.', ':', '-', '--', '-.', ':', '-', '--', '-.', ':']
    markers = ['o', 's', '^', 'v', 'D', '*', 'x', '+', 'p', 'h', '8', 'd']

    # 绘制各条曲线，增加区分度
    for idx, (map_name, data) in enumerate(y_results.items()):
        color = colors[idx % len(colors)]
        linestyle = linestyles[idx % len(linestyles)]
        marker = markers[idx % len(markers)]
        
        # 绘制曲线：线条更粗、标记更大、添加透明度
        plt.plot(x_data, data, 
                 linestyle=linestyle,
                 marker=marker,
                 color=color,
                 markersize=8,
                 linewidth=2.5,
                 alpha=0.85,
                 label=map_name)

    # 设置坐标轴
    if x_log:
        plt.xscale("log")
    if y_log:
        plt.yscale("log")
    
    # 设置纵轴范围（如果指定）
    if y_lim is not None:
        plt.ylim(y_lim)
    
    plt.xlabel(x_label, fontsize=12)
    plt.ylabel(y_label, fontsize=12)
    plt.title(title, fontsize=14, pad=15)
    
    # 优化图例：放在图表外部，避免遮挡
    plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left', fontsize=11)
    
    # 调整布局，给图例留出空间
    plt.subplots_adjust(right=0.82)
    
    plt.grid(True, linestyle='--', alpha=0.4)

    # 自动创建输出目录（如果不存在）
    output_dir = os.path.dirname(save_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    
    # 保存并显示
    plt.savefig(save_path, dpi=300)
    plt.show()


# ==============================
# 李雅普诺夫指数绘图函数
# ==============================

def plot_lyapunov_bar(lyapunov_dict, save_path="outputs/lyapunov_plot.png"):
    """绘制李雅普诺夫指数柱状图
    
    Args:
        lyapunov_dict: dict，键为映射名称，值为李雅普诺夫指数
        save_path: 图片保存路径（默认 "outputs/lyapunov_plot.png"）
    """
    # 设置中文字体支持
    plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
    plt.rcParams["axes.unicode_minus"] = False

    plt.figure(figsize=(10, 6))

    # 提取数据并排序
    sorted_items = sorted(lyapunov_dict.items(), key=lambda x: x[1], reverse=True)
    names = [item[0] for item in sorted_items]
    values = [item[1] for item in sorted_items]

    # 设置颜色：正指数用红色，负指数用蓝色
    colors = ['red' if v > 0 else 'blue' for v in values]

    # 绘制柱状图
    bars = plt.bar(names, values, color=colors, edgecolor='black', linewidth=1)

    # 添加数值标签
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                 f'{height:.4f}',
                 ha='center', va='bottom', fontsize=10)

    # 绘制参考线（李雅普诺夫指数=0）
    plt.axhline(y=0, color='gray', linestyle='--', alpha=0.7)

    # 设置坐标轴和标题
    plt.xlabel('混沌映射类型')
    plt.ylabel('李雅普诺夫指数')
    plt.title('各混沌映射的李雅普诺夫指数对比')
    plt.grid(axis='y', alpha=0.3)

    # 自动创建输出目录
    output_dir = os.path.dirname(save_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # 保存并显示
    plt.savefig(save_path, dpi=300)
    plt.show()