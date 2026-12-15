# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> MathArrange

from manim import *

class MathArrange(Scene):
    def construct(self):
        equations = VGroup(
            MathTex("x^2 + y^2 = r^2"),
            MathTex(r"\frac{d}{dx}f(x) = \lim_{h\to 0}\frac{f(x+h)-f(x)}{h}"),
            MathTex(r"e^{i\pi} + 1 = 0")
        )        
        equations.arrange(DOWN, buff=0.5, aligned_edge=LEFT)        
        self.play(Write(equations))
