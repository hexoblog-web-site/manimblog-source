# -*- coding: utf-8 -*-
"""virtual_time 决定每帧步长：同样帧数下轨迹推进的距离不同。"""
from manim import *
import numpy as np


class FlowVirtualTime(Scene):
    def construct(self):
        title = Text("virtual_time：控制积分步长", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("p += (virtual_time × Δalpha) × f(p)",
                   font="Consolas", font_size=19, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.12)

        def deriv(state):
            return np.array([1.0, 0.0, 0.0])

        def row(y, color, tag, vt):
            label = Text(tag, font="Consolas", font_size=17,
                         color=color).move_to([-5.4, y, 0])
            line = Line([-4.0, y, 0], [4.0, y, 0],
                        color=GREY_D, stroke_width=2)
            dot = Dot(color=color, radius=0.2).move_to([-4.0, y, 0])
            anim = PhaseFlow(deriv, dot, virtual_time=vt,
                             rate_func=linear)
            return label, line, dot, anim

        lab1, line1, d1, a1 = row(1.5, BLUE, "virtual_time=1", 1.0)
        lab2, line2, d2, a2 = row(-1.5, RED, "virtual_time=3", 3.0)
        self.add(title, sub, lab1, line1, d1, lab2, line2, d2)

        note = Text("同样 3 秒，下面走得远（步长更大）",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(a1, a2, run_time=3.0)
        self.wait(0.5)
