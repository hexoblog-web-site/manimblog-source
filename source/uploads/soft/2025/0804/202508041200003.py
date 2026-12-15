# -*- coding: utf-8 -*-
# VectorScene 基本三件套：加平面、加坐标轴、加向量
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> PlaneVectorDemo

from manim import *


class PlaneVectorDemo(VectorScene):
    def construct(self):
        # add_plane 返回 NumberPlane，但不会替你赋值给 self.plane
        self.plane = self.add_plane(animate=True)
        self.add_axes(animate=True)

        title = Text("VectorScene：平面、坐标轴、向量", font_size=32)
        title.to_edge(UP, buff=0.3)
        title.add_background_rectangle(opacity=0.85, buff=0.12)
        self.play(Write(title))
        self.bring_to_front(title)

        # add_vector 默认 animate=True，内部走 GrowArrow
        v = self.add_vector([2.5, 1.5], color=BLUE, stroke_width=8)
        # 列矩阵标签：默认 integer_labels=True 会把 2.5 舍入成 2
        label = self.write_vector_coordinates(v, integer_labels=False,
                                             color=BLUE)
        self.wait(1.2)
