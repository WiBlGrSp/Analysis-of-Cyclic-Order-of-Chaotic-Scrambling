import pandas as pd
import matplotlib.pyplot as plt

# 读取csv数据
df = pd.read_csv("chaos_data.csv")


# 设置图片样式
plt.rcParams["font.family"] = ["SimHei", "Microsoft YaHei", "Arial"]
plt.rcParams["axes.unicode_minus"] = False  # 解决负号显示问题

# 绘制三条曲线
plt.plot(df["N"], df["Logistic"], 'o-', linewidth=2, label='Logistic映射')
plt.plot(df["N"], df["Tent"], 's-', linewidth=2, label='Tent映射')
plt.plot(df["N"], df["Henon"], '^-', linewidth=2, label='Henon映射')

# 标签标题
plt.xlabel("置乱表长度 N")
plt.ylabel("平均置换阶")
plt.title("三种混沌映射置乱平均阶对比曲线")
plt.legend()
plt.grid(True, alpha=0.3)

# 显示+保存图片
plt.savefig("混沌置乱对比图.png", dpi=300, bbox_inches="tight")
plt.show()