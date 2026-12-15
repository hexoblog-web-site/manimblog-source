# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> GradientBasic

from manim import *
import numpy as np
import sympy as sp
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
def bg_image(h=60, w=100, mode=0):
    a = np.zeros((h, w, 4), dtype=np.uint8)
    a[:, :, 3] = 255
    if mode == 0:
        a[:, :, 0] = np.linspace(10, 90, w, dtype=np.uint8)[None, :]
        a[:, :, 2] = np.linspace(60, 160, w, dtype=np.uint8)[None, :]
    elif mode == 1:
        a[:, :, 1] = np.linspace(20, 110, h, dtype=np.uint8)[:, None]
        a[:, :, 2] = np.linspace(40, 130, h, dtype=np.uint8)[:, None]
    else:
        a[:, :, 0] = 120
        a[:, :, 1] = 70
        a[:, :, 2] = np.linspace(30, 140, w, dtype=np.uint8)[None, :]
    return ImageMobject(a)
class GradientFillAnimation(Animation):
    def __init__(self, mobject, colors, **kwargs):
        super().__init__(mobject, **kwargs)
        self.colors = colors
    def interpolate_mobject(self, alpha):
        x = alpha * (len(self.colors) - 1)
        i = min(int(x), len(self.colors) - 2)
        self.mobject.set_fill(interpolate_color(self.colors[i], self.colors[i + 1], x - i),
                              opacity=0.85)
class GradientBasic(Scene):
    def construct(self):
        self.add(head("渐变填充：颜色序列插值", "GradientFillAnimation / interpolate_color"))
        sq = Square(side_length=3.2, color=WHITE).set_fill(BLUE, opacity=0.85)
        self.add(sq)
        self.play(GradientFillAnimation(sq, [BLUE, TEAL, GREEN, YELLOW, RED], run_time=4.6))
        self.play(FadeIn(foot("alpha 线性推进，在相邻颜色之间做插值")), run_time=0.4)
        self.wait(1.2)
