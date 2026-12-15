# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ParallelSuccession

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
class ParallelSuccession(Scene):
    def construct(self):
        self.add(head("顺序播放：Succession", "AnimationGroup / Succession"))
        c = Circle(radius=0.9, color=BLUE).set_fill(BLUE, opacity=0.4)
        s = Square(side_length=1.7, color=YELLOW).set_fill(YELLOW, opacity=0.4)
        self.play(FadeIn(c), run_time=0.8)
        self.play(Transform(c, s), run_time=1.6)
        self.play(c.animate.shift(RIGHT * 3), run_time=1.4)
        self.play(c.animate.shift(LEFT * 3), run_time=1.4)
        self.play(FadeIn(foot("Succession 把多个动画串成一条时间线")), run_time=0.4)
        self.wait(1.0)
