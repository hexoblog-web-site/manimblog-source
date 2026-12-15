# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> FormulaBasic

from manim import *
import numpy as np
import sympy as sp
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
class FormulaBasic(Scene):
    def construct(self):
        self.add(head("公式推导：平方和变完全平方", "TransformMatchingTex"))
        # 关键：把公式切成细粒度子串，TransformMatchingTex 才能识别相同部分(x / ^2 / + / 1)，
        # 让它们平滑飞动配对，其余部分形变——切片越细，变换过程越清晰可见
        a = MathTex("x", "^2", "+", "2", "x", "+", "1").scale(1.5)
        b = MathTex("(", "x", "+", "1", ")", "^2").scale(1.5)
        self.add(a)
        self.wait(0.5)
        self.play(TransformMatchingTex(a, b, path_arc=PI/4), run_time=3.5)
        self.wait(0.8)
        self.play(b.animate.set_color(YELLOW), run_time=1.0)
        self.play(FadeIn(foot("相同子串自动配对，其余部分做形变")), run_time=0.4)
        self.wait(1.2)
