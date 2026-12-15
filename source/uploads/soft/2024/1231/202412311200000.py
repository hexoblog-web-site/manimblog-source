# -*- coding: utf-8 -*-
"""axes.plot 的最小示例：返回的是 ParametricFunction。"""
import os
os.environ["PATH"] = os.pathsep.join([
    "D:/manim-tools/TinyTeX/TinyTeX/bin/windows", os.environ.get("PATH", "")])
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PlotBasic(Scene):
    def construct(self):
        title = cn("axes.plot 画一条函数曲线", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        axes = Axes(x_range=[-3, 3, 1], y_range=[-2, 2, 1],
                    x_length=7.4, y_length=4.2,
                    axis_config={"include_numbers": False,
                                 "tip_width": 0.18, "tip_height": 0.18})
        axes.shift(DOWN * 0.15)
        self.play(Create(axes), run_time=1.0)

        graph = axes.plot(lambda x: np.sin(x), x_range=[-3, 3, 0.1],
                          color=BLUE_C, stroke_width=4)
        self.play(Create(graph), run_time=1.4)

        c0 = cap("axes.plot(lambda x: np.sin(x))",
                 "传一个 x 返回 y 的函数，返回 ParametricFunction", BLUE_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.0)
