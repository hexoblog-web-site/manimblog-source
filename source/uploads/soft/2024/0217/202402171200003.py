# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> X014_06

from manim import *
import numpy as np
from numpy import array, pi, cos, sin
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class X014_06(Scene):
    def construct(self):
        sc = self
        Circle(radius=0.8, stroke_width=1, color=RED, fill_color=YELLOW, fill_opacity=0.5).shift(LEFT * 2)
        self.play(*[FadeIn(_o) for _o in [Circle(radius=0.8, stroke_width=5, color=YELLOW, fill_color=GREEN, fill_opacity=0.5)]], run_time=1.0)
        Circle(radius=0.8, stroke_width=10, color=GREEN, fill_color=RED, fill_opacity=0.5).shift(RIGHT * 2)
        self.wait(0.5)
        self.wait(4.10)
