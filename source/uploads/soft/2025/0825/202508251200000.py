# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> PulsingGlowLine

from manim import *
import numpy as np
from numpy import array
run_time = 1
data = [[1, 2], [3, 4]]
def dot(pos, **kwargs):
    return Dot(pos, **kwargs)
class PulsingGlowLine(Scene):
    def construct(self):
        # 创建基础直线
        line = Line(LEFT, RIGHT, color=BLUE, stroke_width=2).scale(3)
        line.set_stroke(width=2)
        # 第一阶段：绘制基础直线
        self.play(Create(line))
        self.wait(0.5)
        self.wait(4.10)
