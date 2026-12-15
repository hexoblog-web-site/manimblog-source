# -*- coding: utf-8 -*-
"""158-2 坐标轴：刻度标几个、范围装不装得下数据。"""
from manim import *
import numpy as np


def make_axes(x_cfg, y_cfg, length, width, pos):
    ax = Axes(
        x_range=[0, 12, 1],
        y_range=[0, 10, 2],
        x_length=length,
        y_length=width,
        tips=False,
        axis_config={"font_size": 20},
        x_axis_config=x_cfg,
        y_axis_config=y_cfg,
    )
    ax.move_to(pos)
    return ax


class AxesTuning(Scene):
    def construct(self):
        # 第一幕：刻度密度
        ax1 = make_axes(
            {"include_numbers": True}, {"numbers_to_include": [0, 5, 10]},
            5.5, 3.0, [-3.35, 0.85, 0],
        )
        ax2 = make_axes(
            {"numbers_to_include": [0, 3, 6, 9]},
            {"numbers_to_include": [0, 5, 10]},
            5.5, 3.0, [3.35, 0.85, 0],
        )
        t = Text("刻度数字标几个？", font_size=27, color=WHITE)
        t.to_edge(UP, buff=0.45)
        c1 = Text("每格都标：挤在一起", font_size=21, color=RED)
        c1.move_to([-3.35, -1.35, 0])
        c2 = Text("每 3 格标一个", font_size=21, color=GREEN)
        c2.move_to([3.35, -1.35, 0])

        self.play(Create(ax1), run_time=0.9)
        self.play(FadeIn(t), FadeIn(c1), run_time=0.5)
        self.wait(1.1)
        self.play(FadeIn(ax2), FadeIn(c2), run_time=1.0)
        self.wait(1.6)

        # 第二幕：轴装不下数据
        self.play(FadeOut(ax1), FadeOut(ax2), FadeOut(c1), FadeOut(c2),
                  run_time=0.6)
        ax3 = Axes(
            x_range=[0, 10, 2], y_range=[0, 6, 2], x_length=7.0, y_length=3.4,
            tips=False, axis_config={"font_size": 22},
            x_axis_config={"numbers_to_include": [0, 2, 4, 6, 8]},
            y_axis_config={"numbers_to_include": [0, 2, 4, 6]},
        )
        ax3.move_to([-0.4, -0.15, 0])
        g3 = ax3.plot_line_graph([0, 3, 6, 9], [1, 5, 8, 2],
                                 line_color=RED, stroke_width=5)
        t2 = Text("y 轴只到 6，数据却有 8", font_size=27, color=RED)
        t2.to_edge(UP, buff=0.45)
        self.play(Transform(t, t2), FadeIn(ax3), run_time=1.0)
        self.play(Create(g3["line_graph"]),
                  LaggedStart(*[GrowFromCenter(d) for d in g3["vertex_dots"]],
                              lag_ratio=0.15), run_time=1.6)
        self.wait(0.8)

        ax4 = Axes(
            x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=7.0,
            y_length=3.4, tips=False, axis_config={"font_size": 22},
            x_axis_config={"numbers_to_include": [0, 2, 4, 6, 8]},
            y_axis_config={"numbers_to_include": [0, 2, 4, 6, 8]},
        )
        ax4.move_to([-0.4, -0.15, 0])
        g4 = ax4.plot_line_graph([0, 3, 6, 9], [1, 5, 8, 2],
                                 line_color=GREEN, stroke_width=5)
        t3 = Text("把 y_range 放大到 10", font_size=27, color=GREEN)
        t3.to_edge(UP, buff=0.45)
        self.play(Transform(t, t3), FadeOut(ax3), FadeOut(g3),
                  FadeIn(ax4), run_time=0.8)
        self.play(Create(g4["line_graph"]),
                  LaggedStart(*[GrowFromCenter(d) for d in g4["vertex_dots"]],
                              lag_ratio=0.15), run_time=1.4)
        self.wait(1.6)
