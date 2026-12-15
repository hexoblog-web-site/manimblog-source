# -*- coding: utf-8 -*-
"""官方示例：argmin 找极小值采样点，ValueTracker 驱动 dot 滑过去。"""
from manim import *
import numpy as np


class ArgMinBasic(Scene):
    def construct(self):
        title = Text("让一个点滑到曲线最低处", font="STLiti",
                     font_size=29).to_edge(UP, buff=0.35)
        sub = Text("argmin + ValueTracker", font="Consolas",
                   font_size=17, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        ax = Axes(x_range=[0, 10], y_range=[0, 100, 10],
                  axis_config={"include_tip": False}).scale(0.78).shift(DOWN * 0.3)
        labels = VGroup(
            Text("x", font="Consolas", font_size=22).next_to(
                ax.x_axis.get_end(), DOWN, buff=0.18),
            Text("f(x)", font="Consolas", font_size=22).next_to(
                ax.y_axis.get_end(), LEFT, buff=0.18),
        )
        func = lambda x: 2 * (x - 5) ** 2
        graph = ax.plot(func, color=MAROON, x_range=[0, 10])
        t = ValueTracker(0)
        dot = Dot(ax.c2p(0, func(0)), color=YELLOW, radius=0.11)
        dot.add_updater(lambda d: d.move_to(ax.c2p(t.get_value(),
                                                   func(t.get_value()))))
        self.add(ax, labels, graph, dot)

        xs = np.linspace(0, 10, 200)
        xmin = xs[func(xs).argmin()]
        note = Text("采样 200 点：argmin 给出 x≈4.975", font="STLiti",
                    font_size=17, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.3)
        self.play(t.animate.set_value(xmin), run_time=3.0)
        self.wait(0.4)
        guide = DashedLine(ax.c2p(xmin, 0), ax.c2p(xmin, func(xmin)),
                           color=YELLOW, stroke_width=1.5)
        self.play(Create(guide), run_time=0.8)
        self.wait(0.4)
