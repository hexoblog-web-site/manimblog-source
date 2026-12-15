# -*- coding: utf-8 -*-
# 标量乘法：同一个起点，长度缩放、方向可能反转
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> VectorScaleDemo

from manim import *


class VectorScaleDemo(VectorScene):
    def construct(self):
        self.plane = self.add_plane(animate=False)
        title = Text("标量乘法：长度缩放与反向", font_size=32)
        title.to_edge(UP, buff=0.3)
        title.add_background_rectangle(opacity=0.85, buff=0.12)
        self.play(Write(title))
        self.bring_to_front(title)

        v = self.add_vector([1.4, 0.7], color=BLUE, stroke_width=8)
        # at_tip=True 把标签放到箭头外侧，不压在杆上
        lv = self.get_vector_label(v, "v", color=BLUE, at_tip=True)
        self.play(Write(lv))
        self.wait(0.4)

        # 1) 乘 2：方向不变、长度翻倍，用 Transform 原地拉伸
        v2 = Vector([2.8, 1.4], color=YELLOW, stroke_width=8)
        l2 = self.get_vector_label(v2, "2v", color=YELLOW, at_tip=True)
        self.play(Transform(v, v2), Transform(lv, l2), run_time=1.6)
        self.wait(0.4)

        # 2) 乘 -1.5：方向反转
        v3 = Vector([-2.1, -1.05], color=RED, stroke_width=8)
        l3 = self.get_vector_label(v3, "-1.5v", color=RED, at_tip=True)
        l3.next_to(v3.get_end(), DL, buff=0.2)
        self.play(Transform(v, v3), Transform(lv, l3), run_time=1.6)

        note = Text("标量乘负数，方向反转：-1.5v 与 v 指向相反两侧",
                    font_size=20).to_edge(DOWN, buff=0.3)
        self.play(Write(note), run_time=1.2)
        self.wait(1.2)
