# -*- coding: utf-8 -*-
"""158-5 折线图的入场动画，以及只有一个点的情形。"""
from manim import *
import numpy as np


class GrowPlot(Scene):
    def construct(self):
        ax = Axes(
            x_range=[0, 8, 2], y_range=[0, 8, 2], x_length=7.4,
            y_length=4.4, tips=False, axis_config={"font_size": 22},
            x_axis_config={"numbers_to_include": [0, 2, 4, 6]},
            y_axis_config={"numbers_to_include": [0, 2, 4, 6, 8]},
        )
        ax.move_to([-0.5, 0.45, 0])
        xs = [0, 1.6, 3.2, 4.8, 6.4]
        ys = [1, 4, 2, 7, 5]
        g = ax.plot_line_graph(xs, ys, line_color=GREEN, stroke_width=5)
        line = g["line_graph"]
        dots = g["vertex_dots"]

        t = Text("Create 让线从左往右长出来", font_size=26, color=GREEN)
        t.to_edge(UP, buff=0.42)
        self.play(Create(ax), run_time=0.9)
        self.play(FadeIn(t), run_time=0.4)
        self.play(Create(line), run_time=1.7)
        self.wait(0.4)

        t2 = Text("点用 GrowFromCenter 一个个冒出来", font_size=26, color=YELLOW)
        t2.to_edge(UP, buff=0.42)
        self.play(Transform(t, t2), run_time=0.4)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots],
                              lag_ratio=0.18), run_time=1.5)
        self.wait(1.2)

        # 只有一个数据点
        self.play(FadeOut(line), FadeOut(dots), run_time=0.6)
        g1 = ax.plot_line_graph([3], [3.5], line_color=RED, stroke_width=5)
        t3 = Text("只给一个点：有圆点，没有线", font_size=26, color=RED)
        t3.to_edge(UP, buff=0.42)
        note1 = Text('graph["line_graph"] 里一个控制点都没有', font_size=20,
                     color=GREY_A)
        note2 = Text("line_color 只染线，圆点要单独上色", font_size=19,
                     color=GREY_B)
        note = VGroup(note1, note2).arrange(DOWN, buff=0.18)
        note.to_edge(DOWN, buff=0.45)
        self.play(Transform(t, t3), run_time=0.4)
        self.play(GrowFromCenter(g1["vertex_dots"]), run_time=1.0)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.2)
