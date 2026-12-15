# -*- coding: utf-8 -*-
# 向量加法：把第二个向量平移到第一个的终点，再看它们的和
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> VectorAddDemo

from manim import *


class VectorAddDemo(VectorScene):
    def construct(self):
        self.plane = self.add_plane(animate=False)
        title = Text("向量加法：首尾相接", font_size=32)
        title.to_edge(UP, buff=0.3)
        title.add_background_rectangle(opacity=0.85, buff=0.12)
        self.play(Write(title))
        self.bring_to_front(title)

        v1 = self.add_vector([-2.5, 1], color=BLUE, stroke_width=8)
        v2 = self.add_vector([2.5, 1.5], color=YELLOW, stroke_width=8)
        self.play(Write(self.get_vector_label(v1, "v_1", color=BLUE,
                                              at_tip=True)),
                  Write(self.get_vector_label(v2, "v_2", color=YELLOW,
                                              at_tip=True)))

        # 复制一份 v2 平移到 v1 终点：三角形法则的“首尾相接”
        v2_tail = v2.copy().shift(v1.get_end())
        self.play(Create(v2_tail), run_time=1.2)
        vr = self.add_vector([0, 2.5], color=GREEN, stroke_width=8)
        lr = self.get_vector_label(vr, "v_1+v_2", color=GREEN, at_tip=True)
        lr.shift(UP * 0.12)
        self.play(Write(lr))

        note = Text("add_vector 每支都从原点起步，要首尾相接得自己 copy().shift()",
                    font_size=20).to_edge(DOWN, buff=0.3)
        self.play(Write(note), run_time=1.0)
        self.wait(1.2)
