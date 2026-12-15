# -*- coding: utf-8 -*-
"""bounded_graph：两条曲线之间的区域，取 x 范围交集。"""
from manim import *


class AreaBetween(Scene):
    def construct(self):
        title = Text("bounded_graph：两条曲线之间", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        ax = Axes(x_range=[0, 5], y_range=[0, 6], tips=False,
                  x_length=8, y_length=4.6).shift(DOWN * 0.4)
        curve1 = ax.plot(lambda x: 4 * x - x ** 2, x_range=[0, 4],
                         color=BLUE)
        curve2 = ax.plot(lambda x: 0.8 * x ** 2 - 3 * x + 4,
                         x_range=[0, 4], color=GREEN)
        area = ax.get_area(curve2, x_range=[2, 3], bounded_graph=curve1,
                           color=GREY, opacity=0.6)
        self.add(title, ax, curve1, curve2)

        note = Text("两曲线点集反序拼接，闭合成一个区域", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(FadeIn(area), run_time=1.4)
        self.wait(0.6)
