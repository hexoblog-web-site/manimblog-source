# -*- coding: utf-8 -*-
# 矩阵变换网格
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> MatrixDemo

from manim import *


class MatrixDemo(LinearTransformationScene):
    def __init__(self):
        super().__init__(show_coordinates=True, leave_ghost_vectors=True)

    def construct(self):
        title = Text("矩阵变换：网格整体变形", font="STLiti",
                     font_size=28).to_edge(UP)
        self.add(title)
        mat = [[2, 1], [0, 1]]
        note = Text("矩阵 [[2,1],[0,1]]：横向拉伸并错切", font="STLiti",
                    font_size=20, color=YELLOW).to_edge(DOWN)
        self.add(note)
        self.wait(0.5)
        self.apply_matrix(mat, run_time=3.0)
        self.wait(1.2)
