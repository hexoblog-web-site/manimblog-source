# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> CreateCurvedLine

from manim import *

class CreateCurvedLine(Scene):
    def construct(self):
        # 使用 ArcBetweenPoints 替代 Line
        curve = ArcBetweenPoints(
            start=[-2, 1, 0],  # 起点（与原 Line 相同）
            end=[3, 1, 0],     # 终点（与原 Line 相同）
            angle=PI/4,        # 弧度角度，正值向上弯曲，负值向下弯曲
            color=RED,
            stroke_width=5
        )
        
        text = Text("带弧度的线").next_to(curve, DOWN, buff=2)
        self.play(Create(curve), Create(text))
        self.wait(2)
