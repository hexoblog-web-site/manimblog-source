# -*- coding: utf-8 -*-
# 逆变换还原
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> InverseDemo

from manim import *


class InverseDemo(LinearTransformationScene):
    def __init__(self):
        super().__init__(show_coordinates=True, leave_ghost_vectors=True)

    def construct(self):
        title = Text("逆变换：把网格变回原样", font="STLiti",
                     font_size=28).to_edge(UP)
        self.add(title)
        v = self.add_vector([2, 1, 0], color=YELLOW)
        self.wait(0.4)

        m = [[1, 2], [0, 1]]  # det = 1
        self.apply_matrix(m, run_time=2.4)
        self.wait(0.6)
        # apply_inverse 自动用 m 的逆矩阵
        self.apply_inverse(m, run_time=2.4)
        self.wait(1.0)
