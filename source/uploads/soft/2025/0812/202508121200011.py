# -*- coding: utf-8 -*-
# 单位正方形与行列式面积
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> SquareDemo

from manim import *


class SquareDemo(LinearTransformationScene):
    def __init__(self):
        super().__init__(show_coordinates=True, leave_ghost_vectors=True)

    def construct(self):
        title = Text("单位正方形的变换与面积", font="STLiti",
                     font_size=28).to_edge(UP)
        self.add(title)

        # add_unit_square(animate=True) 在 0.22.1 开箱即用
        self.add_unit_square(animate=True)
        self.wait(0.5)

        # 行列式 = 2*2 - 1*1 = 3，面积放大 3 倍
        self.apply_matrix([[2, 1], [1, 2]], run_time=2.8)
        note = Text("行列式 det = 3，面积变成 3 倍", font="STLiti",
                    font_size=21, color=YELLOW).to_edge(DOWN)
        self.play(Write(note), run_time=0.8)
        self.wait(1.2)
