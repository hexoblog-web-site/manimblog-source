# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> SinTrace

from manim import *
import numpy as np

class SinTrace(Scene):
    def construct(self):
        d = Dot(color=BLUE).shift([-PI, 0, 0])
        trace = TracedPath(
            d.get_center,
            stroke_color=PURPLE,
            stroke_width=2,
            dissipating_time=1,
        )
        self.add(d, trace)

        def move_path(x):
            return np.array([x, np.sin(x), 0])

        f = ParametricFunction(move_path, t_range=(-PI, PI))
        self.play(MoveAlongPath(d, f), run_time=3)
        self.wait()
