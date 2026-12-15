# -*- coding: utf-8 -*-
# 向量随矩阵变换与坐标
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> VectorDemo

from manim import *


class VectorDemo(LinearTransformationScene):
    def __init__(self):
        super().__init__(show_coordinates=True, leave_ghost_vectors=True)

    def construct(self):
        title = Text("向量随矩阵一起变换", font="STLiti",
                     font_size=28).to_edge(UP)
        self.add(title)

        # add_vector 接受坐标列表，不必先包成 Arrow
        v = self.add_vector([2, 1, 0], color=YELLOW, animate=True)
        self.wait(0.6)
        self.apply_matrix([[1, -1], [1, 1]], run_time=2.8)
        self.wait(0.6)

        # 变换后的向量：[[1,-1],[1,1]] @ (2,1) = (1,3)
        coord = Matrix([[1], [3]])
        coord.next_to(v, RIGHT, buff=0.3)
        self.play(Write(coord), run_time=0.8)
        self.wait(1.0)
