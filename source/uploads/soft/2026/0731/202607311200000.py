# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        expr1 = MathTex("x^2 + 2x + 1")
        expr2 = MathTex("(x + 1)^2")
        self.play(Transform(expr1, expr2))
        self.wait(1)
