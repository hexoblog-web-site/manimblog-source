# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> PolygonSample

from manim import *
import numpy as np
from numpy import array
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class PolygonSample(Scene):
    def construct(self):
        self._rectangles()
        self.wait()
        self.wait(3.10)
    def _rectangles(self):
        r = Rectangle(width=1.5, height=1)
        self.play(Create(r), run_time=0.5)
        r = Rectangle(width=2, height=1.5)
        self.play(Create(r), run_time=0.5)
        r = Rectangle(width=3, height=2)
        self.play(Create(r), run_time=0.5)
