# -*- coding: utf-8 -*-
"""ComplexHomotopy：传入复平面函数，返回复数，内部转成 (x,y) 坐标。"""
from manim import *
import numpy as np


class HomoComplex(Scene):
    def construct(self):
        title = Text("ComplexHomotopy：复平面上的形变", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        contract = Text("f(z, t) → complex → (real, imag, z)",
                        font="Consolas", font_size=19, color=GREY_B)
        contract.next_to(title, DOWN, buff=0.12)
        plane = ComplexPlane(x_range=[-4, 4, 1], y_range=[-3, 3, 1],
                             x_length=8, y_length=5).shift(DOWN * 0.2)
        self.add(title, contract, plane)

        def hom(z, t):
            return z + 0.35 * t * np.sin(z)

        note = Text("函数接收复数 z，必须把结果作为复数返回",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(ComplexHomotopy(hom, plane), run_time=2.8)
        self.wait(0.5)
