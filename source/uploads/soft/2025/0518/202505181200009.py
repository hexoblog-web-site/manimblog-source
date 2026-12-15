# -*- coding: utf-8 -*-
"""get_riemann_rectangles：dx 越小矩形越密。"""
from manim import *


class RiemannDx(Scene):
    def construct(self):
        title = Text("黎曼矩形：dx 决定分割密度", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        ax = Axes(x_range=[0, 5], y_range=[0, 6], tips=False,
                  x_length=8, y_length=4.6).shift(DOWN * 0.4)
        curve = ax.plot(lambda x: 4 * x - x ** 2, x_range=[0, 4],
                        color=BLUE)
        coarse = ax.get_riemann_rectangles(
            curve, x_range=[1, 3], dx=0.4, color=ORANGE,
            fill_opacity=0.5,
        )
        fine = ax.get_riemann_rectangles(
            curve, x_range=[1, 3], dx=0.1, color=TEAL,
            fill_opacity=0.5,
        )
        self.add(title, ax, curve)

        note1 = Text("橙色 dx=0.4，稀疏", font="STLiti", font_size=18,
                     color=ORANGE).to_edge(DOWN, buff=0.85)
        note2 = Text("青色 dx=0.1，密集，更贴近曲线", font="STLiti",
                     font_size=18, color=TEAL).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note1), FadeIn(note2), run_time=0.4)
        self.play(FadeIn(coarse), run_time=0.8)
        self.play(Transform(coarse, fine), run_time=1.6)
        self.wait(0.6)
