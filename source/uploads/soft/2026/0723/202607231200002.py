# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ParallelAdd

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
class ParallelAdd(Scene):
    def construct(self):
        self.add(head("同时播放：一次 play 传入多个动画", "self.play(a, b)"))
        c = Circle(radius=0.7, color=BLUE).set_fill(BLUE, opacity=0.4).shift(LEFT * 3)
        s = Square(side_length=1.4, color=RED).set_fill(RED, opacity=0.4).shift(RIGHT * 3)
        self.add(c, s)
        self.play(c.animate.shift(UP * 2), s.animate.shift(DOWN * 2), run_time=3.0)
        self.play(c.animate.shift(DOWN * 2), s.animate.shift(UP * 2), run_time=2.2)
        self.play(FadeIn(foot("写在同一个 play 里的动画共享时间轴")), run_time=0.4)
        self.wait(1.0)
