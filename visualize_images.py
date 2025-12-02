import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.colorbar import ColorbarBase
from PIL import Image
import numpy as np
import os

# 设置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# 图像文件列表
image_files = [
    'China_HotDays_1960_Visualized.tif',
    'China_HotDays_1980_Visualized.tif',
    'China_HotDays_2000_Visualized.tif',
    'China_HotDays_2020_Visualized.tif'
]

# 创建图形,为图例预留空间
fig = plt.figure(figsize=(16, 12))
gs = fig.add_gridspec(2, 3, width_ratios=[1, 1, 0.15], hspace=0.3, wspace=0.1)

# 创建2x2的子图(左边两列)
axes = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]),
        fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]

fig.suptitle('中国高温天数变化 (1960-2020)', fontsize=16, fontweight='bold', y=0.98)

# 年份标题
years = [1960, 1980, 2000, 2020]


# 读取并显示每个图像
for idx, (img_file, year) in enumerate(zip(image_files, years)):
    if os.path.exists(img_file):
        # 读取图像
        img = Image.open(img_file)
        img_array = np.array(img)
        
        # 将黑色像素(0,0,0)设置为透明,并将白色背景改为浅灰色
        if len(img_array.shape) == 3:  # RGB图像
            # 创建RGBA图像
            if img_array.shape[2] == 3:
                rgba = np.zeros((img_array.shape[0], img_array.shape[1], 4), dtype=np.uint8)
                
                # 检测黑色像素(背景区域)
                black_mask = (img_array[:, :, 0] < 10) & (img_array[:, :, 1] < 10) & (img_array[:, :, 2] < 10)
                
                # 检测白色像素(数据区域的低值)
                white_mask = (img_array[:, :, 0] > 245) & (img_array[:, :, 1] > 245) & (img_array[:, :, 2] > 245)
                
                # 复制原始颜色
                rgba[:, :, :3] = img_array
                rgba[:, :, 3] = 255  # 默认不透明
                
                # 黑色背景设为浅灰色
                rgba[black_mask, :3] = [240, 240, 240]  # 浅灰色背景
                rgba[black_mask, 3] = 255
                
                img_array = rgba
        
        # 显示图像
        axes[idx].imshow(img_array)
        axes[idx].set_title(f'{year}年', fontsize=14, fontweight='bold', pad=10)
        axes[idx].axis('off')
        axes[idx].set_facecolor('#f0f0f0')  # 设置背景为浅灰色
        
        # 添加边框
        for spine in ['top', 'bottom', 'left', 'right']:
            axes[idx].spines[spine].set_visible(True)
            axes[idx].spines[spine].set_color('black')
            axes[idx].spines[spine].set_linewidth(2)
        axes[idx].axis('on')
        axes[idx].set_xticks([])
        axes[idx].set_yticks([])
    else:
        axes[idx].text(0.5, 0.5, f'文件不存在:\n{img_file}', 
                      ha='center', va='center', fontsize=10)
        axes[idx].axis('off')

# 创建颜色图例(占据右侧整列)
cax = fig.add_subplot(gs[:, 2])

# 定义颜色映射
colors = ['white', 'yellow', 'orange', 'red', 'darkred', 'purple', 'black']
cmap = ListedColormap(colors)
boundaries = [0, 10, 20, 30, 40, 50, 60, 70]
norm = BoundaryNorm(boundaries, cmap.N)

# 创建颜色条
cb = ColorbarBase(cax, cmap=cmap, norm=norm, 
                  boundaries=boundaries, 
                  ticks=[0, 10, 20, 30, 40, 50, 60],
                  spacing='proportional',
                  orientation='vertical')
cb.set_label('高温天数 (天/年)', fontsize=12, fontweight='bold')
cb.ax.tick_params(labelsize=10)

# 保存图表
plt.savefig('China_HotDays_Comparison.png', dpi=300, bbox_inches='tight', facecolor='white')
print("图表已保存为 China_HotDays_Comparison.png")

# 显示图表
plt.show()
