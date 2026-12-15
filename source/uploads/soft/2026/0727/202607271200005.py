# -*- coding: utf-8 -*-
# 渲染命令: manim -qh -r 1920,1080 --fps 60 <本文件> CosFunctionPlot

from manim import *
import numpy as np


class CosFunctionPlot(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-10, 10.3, 1],
            y_range=[-1.5, 1.5, 1],
            x_length=10,
            axis_config={"color": GREEN},
            x_axis_config={
                "numbers_to_include": np.arange(-10, 10.01, 2),
                "numbers_with_elongated_ticks": np.arange(-10, 10.01, 2),
            },
            tips=False,
        )
        axes_labels = axes.get_axis_labels()
        cos_graph = axes.plot(lambda x: np.cos(x), color=RED)
        cos_label = axes.get_graph_label(cos_graph, label="\\cos(x)", color=RED)
        vert_line = axes.get_vertical_line(
            axes.i2gp(TAU, cos_graph), color=YELLOW, line_func=Line
        )
        line_label = axes.get_graph_label(
            cos_graph, r"x=2\pi", x_val=TAU, direction=UR, color=WHITE
        )

        self.play(Create(axes), FadeIn(axes_labels), run_time=1.2)
        self.wait(0.3)
        self.play(Create(cos_graph), run_time=3)
        self.play(FadeIn(cos_label), run_time=0.5)
        self.play(Create(vert_line), FadeIn(line_label), run_time=1.2)
        self.wait(2.5)
