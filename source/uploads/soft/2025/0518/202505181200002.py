# -*- coding: utf-8 -*-
"""get_area 返回 Polygon：曲线采样点与 x 轴点拼成多边形。"""
from manim import *


class AreaBasic(Scene):
    def construct(self):
        title = Text("get_area：曲线与 x 轴围成的面积", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        ax = Axes(x_range=[0, 5], y_range=[0, 6], tips=False,
                  x_length=8, y_length=4.6).shift(DOWN * 0.4)
        curve = ax.plot(lambda x: 4 * x - x ** 2, x_range=[0, 4],
                        color=BLUE)
        area = ax.get_area(curve, x_range=[1, 3], color=YELLOW,
                           opacity=0.6)
        self.add(title, ax, curve)

        note = Text("返回的其实是一个 Polygon 多边形对象", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(FadeIn(area), run_time=1.4)
        self.wait(0.6)
