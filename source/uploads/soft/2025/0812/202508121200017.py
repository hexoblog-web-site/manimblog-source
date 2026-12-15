# -*- coding: utf-8 -*-
# 非线性变换网格弯曲
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> NonlinearDemo

from manim import *


class NonlinearDemo(LinearTransformationScene):
    def __init__(self):
        super().__init__(show_coordinates=True, leave_ghost_vectors=True)

    def construct(self):
        title = Text("非线性变换：网格弯成曲面", font="STLiti",
                     font_size=28).to_edge(UP)
        self.add(title)
        self.wait(0.4)

        # 把平面按极坐标方式弯曲：半径不变，角度按半径缩放
        def bend(p):
            x, y, z = p
            r = np.hypot(x, y)
            if r < 1e-6:
                return p
            a = np.arctan2(y, x) + 0.35 * r
            return np.array([r * np.cos(a), r * np.sin(a), z])

        self.apply_nonlinear_transformation(bend, run_time=3.0)
        self.wait(1.2)
