# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> N113_01

from manim import *
import numpy as np
from numpy import array, pi, cos, sin
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class N113_01(Scene):
    def construct(self):
        sc = self
        d = Dot(color=BLUE)
        c = Circle(color=YELLOW, radius=1)
        self.play(*[FadeIn(_o) for _o in [d, c]], run_time=1.0)
        hand = Arrow(ORIGIN, [0, 1, 0])
        r_anim = Rotate(hand, angle=PI / 2, axis=IN, about_point=ORIGIN)
        self.play(r_anim)
        self.wait(0.5)
        self.wait(3.10)
