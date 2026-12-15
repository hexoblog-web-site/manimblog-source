# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> FormulaExpand

from manim import *
import numpy as np
import sympy as sp
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
class FormulaExpand(Scene):
    def construct(self):
        self.add(head("公式推导：展开与回代", "sp.expand / TransformMatchingTex"))
        x = sp.symbols("x")
        src = sp.expand((2*x - 3) * (x + 5))  # SymPy 展开：2x^2+7x-15
        dst = (2*x - 3) * (x + 5)
        # 细粒度切片 + 弧线运动，让展开式与因式式之间的字符逐块飞动重组
        a = MathTex("2", "x", "^2", "+", "7", "x", "-", "15").scale(1.4)
        b = MathTex("(", "2", "x", "-", "3", ")", "(", "x", "+", "5", ")").scale(1.4)
        self.add(a)
        self.wait(0.5)
        self.play(TransformMatchingTex(a, b, path_arc=PI/4), run_time=3.5)
        self.wait(0.8)
        self.play(TransformMatchingTex(b, a, path_arc=PI/4), run_time=3.0)
        self.play(FadeIn(foot("展开式与因式式之间可以双向切换")), run_time=0.4)
        self.wait(0.8)
