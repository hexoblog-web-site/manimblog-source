# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> N113_02

from manim import *
import numpy as np
from numpy import array, pi, cos, sin
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class N113_02(Scene):
    def construct(self):
        sc = self
        b1 = Rectangle(height=0.2, width=2, color=BLUE_B)
        b2 = Rectangle(height=2, width=0.2, color=BLUE_D)
        vg = VGroup(b1, b2)
        r_anim = Rotating(vg, axis=OUT, angle=TAU, about_point=vg.get_center(), run_time=4)
        self.play(r_anim)
        self.wait(0.5)
        self.wait(4.10)
