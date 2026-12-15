# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> N017_07

from manim import *
import numpy as np
from numpy import array, pi, cos, sin
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class N017_07(Scene):
    def construct(self):
        sc = self
        m = Matrix(data)
        entries = m.get_entries()
        entries[0].set_color(RED)
        entries[1].set_color(GREEN)
        entries[2].set_color(BLUE)
        entries[3].set_color(YELLOW)
        m = Matrix(data)
        entries = m.get_entries()
        self.play(*[FadeIn(_o) for _o in [SurroundingRectangle(entries[0])]], run_time=1.0)
        self.play(*[FadeIn(_o) for _o in [SurroundingRectangle(entries[3])]], run_time=1.0)
        self.wait(1)
        self.wait(0.5)
        self.wait(2.10)
