# -*- coding: utf-8 -*-
"""Homotopy 把圆连续收缩为点：拓扑里的同伦收缩。"""
from manim import *


class HomoShrink(Scene):
    def construct(self):
        title = Text("同伦收缩：圆连续缩成一点", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        ring = Circle(radius=2.4, color=GREY_D, stroke_width=2)
        circle = Circle(radius=2.4, color=BLUE, stroke_width=8)
        self.add(title, ring, circle)

        def homotopy(x, y, z, t):
            return (x * (1 - t), y * (1 - t), z)

        note = Text("灰色是初始位置，t=1 时所有点落到原点",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(Homotopy(homotopy, circle, run_time=3))
        self.wait(0.5)
