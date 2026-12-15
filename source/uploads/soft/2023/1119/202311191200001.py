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
        self._arcs()
        self.wait()
        self.wait(3.10)
    def _arcs(self):
        # 90度圆弧，半径1
        a = Arc(angle=PI / 2, radius=1)
        self.play(Create(a), run_time=0.5)
        # 180度圆弧，半径2
        a = Arc(angle=PI, radius=2)
        self.play(Create(a), run_time=0.5)
        # 30度圆弧，半径2，从270度开始绘制
        a = Arc(angle=PI / 6, start_angle=PI * 1.5, radius=2)
        self.play(Create(a), run_time=0.5)
