# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ParallelGroup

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
class ParallelGroup(Scene):
    def construct(self):
        self.add(head("同时播放：AnimationGroup", "lag_ratio = 0"))
        shapes = VGroup(*[Dot(radius=0.18, color=c) for c in (BLUE, GREEN, YELLOW, RED)])
        shapes.arrange(RIGHT, buff=1.5).shift(DOWN * 1.5)
        self.add(shapes)
        self.play(AnimationGroup(*[d.animate.shift(UP * 3) for d in shapes],
                                 lag_ratio=0), run_time=3.0)
        self.play(AnimationGroup(*[d.animate.shift(DOWN * 3) for d in shapes],
                                 lag_ratio=0), run_time=2.2)
        self.play(FadeIn(foot("lag_ratio 为 0 时与并列写进 play 等价")), run_time=0.4)
        self.wait(1.0)
