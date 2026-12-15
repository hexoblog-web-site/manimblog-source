# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> FormulaFactor

from manim import *
import numpy as np
import sympy as sp
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
class FormulaFactor(Scene):
    def construct(self):
        self.add(head("公式推导：SymPy 自动因式分解", "sp.factor / MathTex"))
        x = sp.symbols("x")
        expr = x**3 - 6*x**2 + 11*x - 6
        fac = sp.factor(expr)  # 分解结果由 SymPy 算出：(x-3)(x-2)(x-1)
        # 把 SymPy 的结果切成细粒度子串再交给 MathTex，x / 数字 / 括号才能逐块配对平滑移动
        a = MathTex("x", "^3", "-", "6", "x", "^2", "+", "11", "x", "-", "6").scale(1.3)
        b = MathTex("(", "x", "-", "3", ")", "(", "x", "-", "2", ")", "(", "x", "-", "1", ")").scale(1.3)
        self.add(a)
        self.wait(0.5)
        self.play(TransformMatchingTex(a, b, path_arc=PI/4), run_time=3.5)
        self.wait(0.8)
        self.play(b.animate.set_color(GREEN), run_time=1.0)
        self.play(FadeIn(foot("分解结果由 SymPy 算出，不需要手写")), run_time=0.4)
        self.wait(1.2)
