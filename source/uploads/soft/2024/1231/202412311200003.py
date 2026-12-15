# -*- coding: utf-8 -*-
"""colorscale：按 y 值渐变；不传 x_range 会抛 TypeError。"""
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


class ColorScale(Scene):
    def construct(self):
        title = cn("colorscale：按数值给曲线上色", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        # 左：单色
        ax1 = Axes(x_range=[-3, 3, 1], y_range=[-2, 2, 1],
                   x_length=4.4, y_length=2.8,
                   axis_config={"include_numbers": False,
                                "stroke_width": 2}).shift(
            LEFT * 3.4 + UP * 0.6)
        g1 = ax1.plot(lambda x: np.sin(x), x_range=[-3, 3, 0.1],
                      color=BLUE_C, stroke_width=4)
        l1 = mono("color=BLUE", 15, BLUE_C).next_to(ax1, UP, buff=0.26)
        self.play(Create(ax1), FadeIn(l1), run_time=0.8)
        self.play(Create(g1), run_time=1.2)

        # 右：colorscale
        ax2 = Axes(x_range=[-3, 3, 1], y_range=[-2, 2, 1],
                   x_length=4.4, y_length=2.8,
                   axis_config={"include_numbers": False,
                                "stroke_width": 2}).shift(
            RIGHT * 3.4 + UP * 0.6)
        g2 = ax2.plot(lambda x: np.sin(x), x_range=[-3, 3, 0.1],
                      colorscale=[BLUE, YELLOW, RED], stroke_width=4)
        l2 = mono("colorscale=[BLUE, YELLOW, RED]", 14, TEAL_C).next_to(
            ax2, UP, buff=0.26)
        self.play(Create(ax2), FadeIn(l2), run_time=0.8)
        self.play(Create(g2), run_time=1.2)

        # 坑：不传 x_range
        box = RoundedRectangle(width=9.6, height=0.98, corner_radius=0.1,
                              fill_color="#3B0A0A", fill_opacity=0.55,
                              stroke_color=RED, stroke_width=2)
        box.shift(DOWN * 1.25)
        t1 = mono("axes.plot(f, colorscale=[...])", 16, RED_C)
        t2 = mono("TypeError: object of type 'NoneType' has no len()", 15,
                  ORANGE)
        txt = VGroup(t1, t2).arrange(DOWN, buff=0.1).move_to(box.get_center())
        self.play(FadeIn(box), run_time=0.4)
        self.play(FadeIn(txt), run_time=0.6)

        c0 = cap("colorscale needs x_range: pass [x_min, x_max, step]",
                 "不显式给 x_range 会直接崩，0.22.1 里 x_range 为 None 时被 len()",
                 TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.2)
