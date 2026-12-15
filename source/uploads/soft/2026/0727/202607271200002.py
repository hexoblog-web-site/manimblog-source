# -*- coding: utf-8 -*-
# 渲染命令: manim -qh -r 1920,1080 --fps 60 <本文件> SinFunctionPlot

from manim import *
import numpy as np


class SinFunctionPlot(Scene):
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
        sin_graph = axes.plot(lambda x: np.sin(x), color=BLUE)
        sin_label = axes.get_graph_label(
            sin_graph, "\\sin(x)", x_val=-10, direction=UP / 2, color=BLUE
        )

        self.play(Create(axes), FadeIn(axes_labels), run_time=1.2)
        self.wait(0.3)
        self.play(Create(sin_graph), run_time=3)
        self.play(FadeIn(sin_label), run_time=0.5)
        self.wait(2.5)
