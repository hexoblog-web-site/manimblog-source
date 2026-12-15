# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> CircleSample

from manim import *
import numpy as np
from numpy import array
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class CircleSample(Scene):
    def construct(self):
        self._ellipses()
        self.wait()
        self.wait(3.10)
    def _ellipses(self):
        e = Ellipse(width=1, height=0.5)
        self.play(Create(e), run_time=0.5)
        e = Ellipse(width=2, height=1)
        self.play(Create(e), run_time=0.5)
        e = Ellipse(width=3, height=1.5)
        self.play(Create(e), run_time=0.5)
