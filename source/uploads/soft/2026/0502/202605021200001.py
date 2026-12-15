# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 创建涟漪圆环列表
        self.ripples = []
        self.glow_layers = []

        # 创建多个同心圆环作为涟漪
        for i in range(num_ripples):
            # 确定当前涟漪的颜色
            if self.use_multiple_colors:
                ripple_color = self.colors[i % len(self.colors)]
            else:
                ripple_color = self.colors[0]

            # 使用Circle创建圆环，初始半径为最小半径
            circle = Circle(
                radius=min_radius,
                stroke_color=ripple_color,
                stroke_width=2,
                fill_opacity=0,
            ).move_to(mobject.get_center())

            self.ripples.append(circle)

            # 为每个涟漪创建发光层
            glow_group = []
            for j in range(glow_num):
                glow = circle.copy()
                glow_group.append(glow)
            self.glow_layers.append(glow_group)
        self.wait(1)
