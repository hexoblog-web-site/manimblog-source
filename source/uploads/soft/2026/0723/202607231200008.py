# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ParallelLagged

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
class ParallelLagged(Scene):
    def construct(self):
        self.add(head("依次启动：LaggedStart", "lag_ratio = 0.3"))
        shapes = VGroup(*[Square(side_length=0.9, color=c).set_fill(c, opacity=0.4)
                          for c in (BLUE, GREEN, YELLOW, RED)])
        shapes.arrange(RIGHT, buff=0.9)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.8) for s in shapes],
                              lag_ratio=0.3), run_time=3.2)
        self.play(LaggedStart(*[s.animate.shift(DOWN * 1.8) for s in shapes],
                              lag_ratio=0.3), run_time=2.4)
        self.play(FadeIn(foot("lag_ratio 控制相邻动画错开的启动时间")), run_time=0.4)
        self.wait(0.8)
