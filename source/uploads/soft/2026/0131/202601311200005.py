# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> TriangleRightAngle

from manim import *

class TriangleRightAngle(Scene):
    def construct(self):
        # 创建直角三角形
        A = LEFT * 2
        B = ORIGIN
        C = UP * 2
        
        triangle = Polygon(A, B, C, color=BLUE)
        
        # 在B点处创建直角标记
        right_angle = RightAngle(
            Line(A, B),
            Line(B, C),
            length=0.3,
            quadrant=(-1, 1),
            color=RED,
            stroke_width=6
        )
        
        self.play(Create(triangle), Create(right_angle))
        self.wait(2)
