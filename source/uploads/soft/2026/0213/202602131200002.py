# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> TransformByAnimate

from manim import *
class TransformByAnimate(Scene):
    def construct(self):
        square = Square(color=BLUE, fill_opacity=0.7)
        self.play(Create(square))
        circle = Circle(radius=1, color=RED, fill_opacity=0.7)
        self.play(Transform(square, circle), run_time=1.5)
        self.play(square.animate.set_fill(YELLOW).scale(1.2))
        self.wait(1)
