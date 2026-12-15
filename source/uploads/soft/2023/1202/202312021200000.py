# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> N017_06

from manim import *
import numpy as np
from numpy import array, pi, cos, sin
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class N017_06(Scene):
    def construct(self):
        sc = self
        m = Matrix(data)
        rows = m.get_rows()
        rows[0].set_color(RED)
        rows[1].set_color(GREEN)
        m = Matrix(data)
        self.play(FadeIn(m), run_time=1.0)
        columns = m.get_columns()
        columns[0].set_color(BLUE)
        columns[1].set_color(YELLOW)
        self.wait(1)
        self.wait(0.5)
        self.wait(3.10)
