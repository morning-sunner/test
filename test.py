import ezdxf
import matplotlib.pyplot as plt
import numpy as np

def read_dxf_and_plot(dxf_file_path):
    # 1. 读取DXF文件
    doc = ezdxf.readfile(dxf_file_path)
    msp = doc.modelspace()  # 获取模型空间（所有图形元素的主要存储位置）
    print(f"成功读取DXF文件，模型空间包含 {len(msp)} 个图形实体")

    # 2. 初始化绘图
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_aspect('equal')  # 等比例显示，避免图形拉伸
    ax.set_title("DWG转换为DXF后的图形显示", fontsize=12)
    ax.set_xlabel("X坐标")
    ax.set_ylabel("Y坐标")

    # 3. 遍历并绘制不同类型的图形实体
    for entity in msp:
        # 绘制直线（LINE）
        if entity.dxftype() == 'LINE':
            x1, y1, _ = entity.dxf.start  # 起点坐标
            x2, y2, _ = entity.dxf.end    # 终点坐标
            ax.plot([x1, x2], [y1, y2], 'b-', linewidth=1, label='直线' if '直线' not in ax.get_legend_handles_labels()[1] else "")
        
        # 绘制圆（CIRCLE）
        elif entity.dxftype() == 'CIRCLE':
            x, y, _ = entity.dxf.center  # 圆心坐标
            r = entity.dxf.radius        # 半径
            theta = np.linspace(0, 2 * np.pi, 100)  # 圆的采样点
            cx = x + r * np.cos(theta)
            cy = y + r * np.sin(theta)
            ax.plot(cx, cy, 'r-', linewidth=1, label='圆' if '圆' not in ax.get_legend_handles_labels()[1] else "")
        
        # 绘制轻量多段线（LWPOLYLINE，CAD中最常用的多边形/折线）
        elif entity.dxftype() == 'LWPOLYLINE':
            points = entity.get_points()  # 获取多段线顶点坐标 [(x1,y1), (x2,y2), ...]
            x = [p[0] for p in points]
            y = [p[1] for p in points]
            if entity.closed:  # 闭合多段线（多边形）
                ax.fill(x, y, alpha=0.3, color='g', label='闭合多段线' if '闭合多段线' not in ax.get_legend_handles_labels()[1] else "")
                ax.plot(x + [x[0]], y + [y[0]], 'g-', linewidth=1)
            else:
                ax.plot(x, y, 'g-', linewidth=1, label='多段线' if '多段线' not in ax.get_legend_handles_labels()[1] else "")

    # 4. 优化图例和显示
    ax.legend(loc='upper right')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()

# 主函数调用（替换为你的DXF文件路径，DWG需先转DXF）
if __name__ == "__main__":
    DXF_FILE = "南京.dxf"  # 替换为实际的DXF文件路径
    try:
        read_dxf_and_plot(DXF_FILE)
    except FileNotFoundError:
        print(f"错误：未找到文件 {DXF_FILE}，请检查路径是否正确")
    except ezdxf.DXFStructureError:
        print("错误：DXF文件格式损坏或版本不支持（推荐DXF R2010及以上）")