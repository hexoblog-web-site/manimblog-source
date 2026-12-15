# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> PainfulCatchUp

from manim import *
class PainfulCatchUp(Scene):
    def construct(self):
        # 手动列方程并求解
        # 设 t 为乙出发后的时间，甲的位置：2*(t+?)，乙的位置：10+5*t
        # 如果同时出发：2t = 10+5t → t = -10/3 负数无意义
        # 改甲先出发2秒：2(t+2) = 10+5t → 2t+4=10+5t → -3t=6 → t=-2 还是负
        # 必须反复调整题设，手算满足实际情况的初始条件
        # 这里干脆让乙追甲，甲在乙前面：
        # 甲在x=10以v=2向前，乙在x=0以v=5同时出发 → 5t = 10+2t → 3t=10 → t=10/3
        v1, v2 = 2, 5
        t_meet = 10/3   # 手动解出的结果
        meet_x = 5 * t_meet  # 再手动算相遇位置

        # 甲和乙的轨迹只能硬编码
        def pos1(t):
            return 10 + v1 * t
        def pos2(t):
            return v2 * t

        # 然后创建动画……
