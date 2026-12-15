# -*- coding: utf-8 -*-
# 提升层脚本：可独立运行。

from manim import *
import sympy as sp
import numpy as np

class SpringCompare(Scene):
    def construct(self):
        t = sp.Symbol("t", real=True)
        f1 = sp.lambdify(t, 2 * sp.cos(2 * t), "numpy")
        f2 = sp.lambdify(t, 2 * sp.cos(t), "numpy")

        number_line = NumberLine(x_range=[-3, 3, 1], length=8).shift(DOWN * 1.5)
        self.play(Create(number_line), run_time=1.5)

        b1 = Circle(radius=0.16, color=RED, fill_opacity=0.85).move_to(
            number_line.number_to_point(2) + UP * 0.9)
        b2 = Circle(radius=0.16, color=BLUE, fill_opacity=0.85).move_to(
            number_line.number_to_point(2) + UP * 0.2)
        label = Text("红：k=4（ω=2）　蓝：k=1（ω=1）", font="STLiti", font_size=22).to_edge(UP)
        self.play(DrawBorderThenFill(b1), DrawBorderThenFill(b2), Write(label), run_time=1.5)

        tracker = ValueTracker(0)
        b1.add_updater(lambda m: m.set_x(number_line.number_to_point(f1(tracker.get_value()))[0]))
        b2.add_updater(lambda m: m.set_x(number_line.number_to_point(f2(tracker.get_value()))[0]))
        self.play(tracker.animate.set_value(6), run_time=6, rate_func=linear)
        self.wait(1.5)
