# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> DifferentCurves

from manim import *

class DifferentCurves(Scene):
    def construct(self):
        # 向上弯曲
        curve1 = Line([-3, 2, 0], [3, 2, 0], path_arc=PI/2, color=RED)
        label1 = Text("向上弯曲 (π/2)", font_size=24).next_to(curve1, UP)
        
        # 轻微弯曲
        curve2 = Line([-3, 0, 0], [3, 0, 0], path_arc=PI/6, color=BLUE)
        label2 = Text("轻微弯曲 (π/6)", font_size=24).next_to(curve2, UP)
        
        # 向下弯曲
        curve3 = Line([-3, -2, 0], [3, -2, 0], path_arc=-PI/3, color=GREEN)
        label3 = Text("向下弯曲 (-π/3)", font_size=24).next_to(curve3, DOWN)
        
        self.play(Create(curve1), Write(label1))
        self.play(Create(curve2), Write(label2))
        self.play(Create(curve3), Write(label3))
        self.wait(2)
