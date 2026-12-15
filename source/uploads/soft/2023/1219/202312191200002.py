# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> Z0039

from manim import *
import numpy as np
from numpy import array, pi, cos, sin
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class Z0039(Scene):
    def construct(self):
        sc = self
        self.play(*[FadeIn(_o) for _o in [NumberLine(x_range=[-10, 10, 2], length=10, include_numbers=True)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [NumberLine(x_range=[-3, 3, 0.5], length=12, include_numbers=True)]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [NumberLine(x_range=[-5, 5 + 1, 1], length=6, include_numbers=True, include_tip=True, rotation=10 * DEGREES)]], run_time=1.0)
        self.wait(0.5)
        self.wait(2.10)
