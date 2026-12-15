# -*- coding: utf-8 -*-
"""158-1 一组数据怎么变成一条折线。"""
from manim import *
import numpy as np


class PlotBasics(Scene):
    def construct(self):
        ax = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 10, 2],
            x_length=7.4,
            y_length=4.4,
            tips=False,
            x_axis_config={"numbers_to_include": np.arange(0, 11, 2)},
            y_axis_config={"numbers_to_include": np.arange(0, 11, 2)},
        )
        ax.move_to([-0.6, 0.55, 0])

        xs = [0, 2, 4, 6, 8]
        ys = [1, 6, 3, 8, 5]
        graph = ax.plot_line_graph(xs, ys, line_color=YELLOW, stroke_width=5)
        line = graph["line_graph"]
        dots = graph["vertex_dots"]

        t = Text("五组实验数据，先画成点", font_size=26, color=GREEN)
        t.to_edge(UP, buff=0.38)
        self.play(Create(ax), run_time=0.9)
        self.play(FadeIn(t), run_time=0.4)
        self.play(
            LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.2),
            run_time=1.5,
        )
        self.wait(0.5)

        t2 = Text("按 x 从小到大连起来", font_size=26, color=YELLOW)
        t2.to_edge(UP, buff=0.38)
        self.play(Transform(t, t2), run_time=0.4)
        self.play(Create(line), run_time=1.7)
        self.wait(0.5)

        lab1 = Text('graph["line_graph"]', font_size=20, color=YELLOW)
        lab1.move_to([0.35, -2.55, 0])
        lab2 = Text('graph["vertex_dots"]', font_size=20, color=GREEN)
        lab2.move_to([0.35, -2.95, 0])
        self.play(
            FadeIn(lab1),
            Indicate(line, color=WHITE, scale_factor=1.02),
            run_time=1.0,
        )
        self.play(
            FadeIn(lab2),
            LaggedStart(*[Indicate(d, color=WHITE, scale_factor=1.8)
                          for d in dots], lag_ratio=0.12),
            run_time=1.2,
        )
        self.wait(1.2)
