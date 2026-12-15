# -*- coding: utf-8 -*-
"""ComplexHomotopy 返回 float 的静默陷阱：虚部被当成 0，图形压平。"""
from manim import *
import numpy as np


class HomoFloatTrap(Scene):
    def construct(self):
        title = Text("返回 float 的陷阱：虚部悄悄变 0", font="STLiti",
                     font_size=29).to_edge(UP, buff=0.35)
        sub = Text("float → .real = 自身, .imag = 0", font="Consolas",
                   font_size=19, color=GREY_B).next_to(title, DOWN,
                                                       buff=0.12)

        def row(y, color, tag):
            label = Text(tag, font="Consolas", font_size=18,
                         color=color).move_to([-5.5, y, 0])
            sq = Square(side_length=2.2, color=color, stroke_width=7)
            sq.shift([3.0, y, 0])
            return label, sq

        lab1, sq1 = row(1.5, TEAL, "complex OK")
        lab2, sq2 = row(-1.5, RED, "float trap")
        self.add(title, sub, lab1, lab2, sq1, sq2)

        a1 = ComplexHomotopy(lambda z, t: z * (1 + 0.5 * t), sq1)
        a2 = ComplexHomotopy(lambda z, t: abs(z), sq2)
        note = Text("上排正常放大，下排被压成一条线",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(a1, a2, run_time=2.6)
        self.wait(0.6)
