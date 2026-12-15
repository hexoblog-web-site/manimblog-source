# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> Z0052

from manim import *
import numpy as np
from numpy import array, pi, cos, sin
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class Z0052(Scene):
    def construct(self):
        sc = self
        s = Square(side_length=1, color=BLUE, fill_opacity=0.6)
        self.play(*[FadeIn(_o) for _o in [s]], run_time=1.0)
        self.play(s.animate.shift(RIGHT))
        self.play(s.animate.shift(UP))
        self.play(s.animate.shift(LEFT * 2))
        self.play(s.animate.shift(DOWN * 3))
        self.play(s.animate.move_to(ORIGIN))
        self.wait(0.5)
