# -*- coding: utf-8 -*-
"""158-4 折线还是平滑：折角磨圆之后，中间值是插值编的。"""
from manim import *
import numpy as np


class SmoothOrCorner(Scene):
    def construct(self):
        ax = Axes(
            x_range=[0, 5, 1], y_range=[0, 8, 2], x_length=7.8,
            y_length=4.0, tips=False, axis_config={"font_size": 22},
            x_axis_config={"numbers_to_include": [0, 1, 2, 3, 4]},
            y_axis_config={"numbers_to_include": [0, 2, 4, 6, 8]},
        )
        ax.move_to([-0.75, 0.55, 0])
        xs = [0.3, 1.2, 2.1, 3.0, 3.9]
        ys = [2, 6, 2, 6, 2]
        pts = [ax.c2p(x, y) for x, y in zip(xs, ys)]

        g = ax.plot_line_graph(xs, ys, line_color=YELLOW, stroke_width=5)
        line = g["line_graph"]
        dots = g["vertex_dots"]

        t = Text("五个点，连成折线", font_size=26, color=YELLOW)
        t.to_edge(UP, buff=0.42)
        self.play(Create(ax), run_time=0.9)
        self.play(Create(g["line_graph"]),
                  LaggedStart(*[GrowFromCenter(d) for d in dots],
                              lag_ratio=0.12), run_time=1.6)
        self.play(FadeIn(t), run_time=0.5)
        self.wait(1.0)

        smooth = VMobject(color=TEAL_C, stroke_width=5).set_points_smoothly(pts)
        t2 = Text("set_points_smoothly：折角磨圆", font_size=26, color=TEAL_C)
        t2.to_edge(UP, buff=0.42)
        self.play(Transform(t, t2), Transform(line, smooth), run_time=1.9)

        seg = DashedLine(ax.c2p(1.2, 6), ax.c2p(2.1, 2), color=GREY_B,
                         dash_length=0.12)
        hint = Text("虚线这一段，两点之间没有数据", font_size=21, color=GREY_A)
        hint.to_edge(DOWN, buff=0.5)
        self.play(Create(seg), FadeIn(hint), run_time=0.9)
        self.wait(0.6)

        t3 = Text("弧线上的值，全是插值算出来的", font_size=26, color=ORANGE)
        t3.to_edge(UP, buff=0.42)
        self.play(Transform(t, t3), run_time=0.5)
        self.wait(1.4)

        corner = VMobject(color=GREEN, stroke_width=5)
        corner.set_points_as_corners(pts)
        t4 = Text("折线图用直线段：不替数据猜值", font_size=26, color=GREEN)
        t4.to_edge(UP, buff=0.42)
        self.play(FadeOut(seg), FadeOut(hint), Transform(t, t4),
                  Transform(line, corner), run_time=1.7)
        self.wait(1.8)
