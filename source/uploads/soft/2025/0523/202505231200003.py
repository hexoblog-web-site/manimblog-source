# -*- coding: utf-8 -*-
"""Homotopy 的函数契约：(x,y,z,t) 映射成新的 (x,y,z)。"""
from manim import *
import numpy as np


class HomoWave(Scene):
    def construct(self):
        title = Text("Homotopy：逐点改写坐标", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        contract = Text("(x, y, z, t) → (x′, y′, z′)", font="Consolas",
                        font_size=20, color=GREY_B)
        contract.next_to(title, DOWN, buff=0.12)
        square = Square(side_length=2.4, color=BLUE, stroke_width=6)
        self.add(title, contract, square)

        def homotopy(x, y, z, t):
            return (x, y + 0.45 * np.sin(x * 2 + t * PI), z)

        note = Text("t 从 0 到 1，每个点按函数算出的新坐标移动",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(Homotopy(homotopy, square, rate_func=linear, run_time=3))
        self.wait(0.5)
