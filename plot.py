"""
绘图模块

提供实验结果的可视化功能
"""
import matplotlib.pyplot as plt


# ==============================
# 通用绘图函数
# ==============================

def plot_results(N_list, results, save_path="chaos_plot.png",
                 x_label="N", y_label="Value", title="Chaos Comparison"):
    """绘制混沌映射置乱性能对比图
    
    支持多曲线对比，自动循环使用不同样式和颜色
    
    Args:
        N_list: x 轴数据列表（置乱长度）
        results: dict，键为映射名称，值为对应的 y 轴数据列表
        save_path: 图片保存路径（默认 "chaos_plot.png"）
        x_label: x 轴标签（默认 "N"）
        y_label: y 轴标签（默认 "Value"）
        title: 图表标题（默认 "Chaos Comparison"）
    """
    # 设置中文字体支持
    plt.rcParams["font.family"] = ["SimHei", "Microsoft YaHei", "Arial"]
    plt.rcParams["axes.unicode_minus"] = False

    plt.figure(figsize=(10, 5))

    # 预设样式：支持 12+ 条曲线的自动循环
    markers = ['o-', 's-', '^-', 'v-', 'D-', '*-', 'x-', '+-', 'p-', 'h-', '8-', 'd-']
    colors = [
        'red', 'green', 'blue', 'magenta', 'cyan', 'black',
        'orange', 'purple', 'brown', 'pink', 'gray', 'olive'
    ]

    # 绘制各条曲线
    for i, (name, data) in enumerate(results.items()):
        mk = markers[i % len(markers)]
        co = colors[i % len(colors)]
        plt.plot(N_list, data, mk, color=co, label=name)

    # 设置坐标轴和图例
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title)
    plt.legend()
    plt.grid(alpha=0.3)

    # 保存并显示
    plt.savefig(save_path, dpi=300)
    plt.show()