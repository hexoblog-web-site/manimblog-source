# -*- coding: utf-8 -*-
"""PhaseFlow 用欧拉法推进：每帧 p += dt * f(p)，轨迹由 TracedPath 留下。"""
from manim import *
import numpy as np


class FlowHarmonic(Scene):
    def construct(self):
        title = Text("PhaseFlow：谐振子的相空间轨迹", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        axes = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1],
                    x_length=6, y_length=6).shift(DOWN * 0.3)
        labels = axes.get_axis_labels(
            Text("x", font="Consolas", font_size=18),
            Text("v", font="Consolas", font_size=18),
        )
        self.add(title, axes, labels)

        def deriv(state):
            return np.array([state[1], -state[0], 0.0])

        dot = Dot(point=axes.c2p(1.0, 0.0), color=YELLOW, radius=0.13)
        trace = TracedPath(dot.get_center, stroke_color=BLUE,
                           stroke_width=4)
        self.add(dot, trace)

        note = Text("每帧按 dx/dt=v、dv/dt=-x 推进一小步",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(PhaseFlow(deriv, dot, virtual_time=4.0,
                            rate_func=linear), run_time=4.0)
        self.wait(0.5)
