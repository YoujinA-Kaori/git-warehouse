import numpy as np
import matplotlib.pyplot as plt

# 定义基础输出 y1(t)
def y1(t):
    return np.piecewise(t, [t < 0, (t >= 0) & (t < 1), (t >= 1) & (t < 2), t >= 2], 
                        [0, lambda t: 2*t, lambda t: 4-2*t, 0])

t = np.linspace(-2, 5, 1000)

# (a) 计算 y2(t)
y2 = y1(t) - y1(t-2)

# (b) 计算 y3(t)
y3 = y1(t+1) + y1(t)

# 绘图
fig, axs = plt.subplots(2, 1, figsize=(8, 8), sharex=True)

# 绘制 y2(t)
axs[0].plot(t, y2, 'g', lw=2)
axs[0].set_title('(a) Response $y_2(t) = y_1(t) - y_1(t-2)$')
axs[0].grid(True, linestyle='--')
axs[0].set_ylim(-2.5, 2.5)
axs[0].set_xticks(np.arange(-2, 6, 1))
axs[0].axhline(0, color='black', lw=1)
axs[0].axvline(0, color='black', lw=1)

# 绘制 y3(t)
axs[1].plot(t, y3, 'r', lw=2)
axs[1].plot(t, y1(t+1), 'b--', alpha=0.5, label='$y_1(t+1)$ (Shifted Left)') # 画出虚线辅助理解
axs[1].plot(t, y1(t), 'm--', alpha=0.5, label='$y_1(t)$ (Original)')     # 画出虚线辅助理解
axs[1].set_title('(b) Response $y_3(t) = y_1(t+1) + y_1(t)$ (Forms a Trapezoid)')
axs[1].legend()
axs[1].grid(True, linestyle='--')
axs[1].set_ylim(-0.5, 2.5)
axs[1].set_xticks(np.arange(-2, 6, 1))
axs[1].axhline(0, color='black', lw=1)
axs[1].axvline(0, color='black', lw=1)

plt.tight_layout()
plt.show()