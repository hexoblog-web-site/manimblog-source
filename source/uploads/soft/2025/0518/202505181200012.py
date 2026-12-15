# -*- coding: utf-8 -*-
"""input_sample_type：矩形的高度取左端、右端还是中点。"""
from manim import *


class RiemannSample(Scene):
    def construct(self):
        title = Text("采样位置：左端 / 右端 / 中点", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        ax = Axes(x_range=[0, 5], y_range=[0, 6], tips=False,
                  x_length=8, y_length=4.6).shift(DOWN * 0.4)
        curve = ax.plot(lambda x: 4 * x - x ** 2, x_range=[0, 4],
                        color=BLUE)
        left = ax.get_riemann_rectangles(
            curve, x_range=[1, 3], dx=0.25,
            input_sample_type="left", color=YELLOW, fill_opacity=0.55,
        )
        right = ax.get_riemann_rectangles(
            curve, x_range=[1, 3], dx=0.25,
            input_sample_type="right", color=RED, fill_opacity=0.55,
        )
        self.add(title, ax, curve, left)

        note = Text("同一条曲线，取点位置不同，矩形高度就不同",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(Transform(left, right), run_time=2.0)
        self.wait(0.6)
