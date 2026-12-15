# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> TraceDemo

from manim import *
import numpy as np

class TraceDemo(Scene):
    def construct(self):
        d = Dot().shift(LEFT * 2)
        trace = TracedPath(
            d.get_center,
            stroke_color=GREEN,
            stroke_width=3,
        )
        self.add(d, trace)

        def move_path(t):
            x = t
            y = 2 - 0.5 * t**2
            return np.array([x, y, 0])

        f = ParametricFunction(
            move_path,
            t_range=(-3, 3),
        )
        self.play(MoveAlongPath(d, f),run_time=3)
        self.wait()
