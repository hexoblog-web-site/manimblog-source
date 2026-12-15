# -*- coding: utf-8 -*-
"""rotate 绕自身中心，rotate_about_origin 绕世界原点。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PivotCompare(Scene):
    def construct(self):
        title = cn("绕自身转，还是绕原点转", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        axes = Axes(x_range=[-3, 3, 1], y_range=[-2.5, 2.5, 1],
                    x_length=7, y_length=5,
                    axis_config={"stroke_opacity": 0.4})
        self.play(Create(axes), run_time=0.7)

        sq1 = Square(side_length=0.9, color=BLUE_C, fill_opacity=0.3).move_to(
            RIGHT * 2.2 + UP * 1.0)
        sq2 = Square(side_length=0.9, color=ORANGE, fill_opacity=0.3).move_to(
            RIGHT * 2.2 + DOWN * 1.0)
        d1 = Dot(RIGHT * 2.2 + UP * 1.0, color=BLUE_C, radius=0.07)
        d2 = Dot(RIGHT * 2.2 + DOWN * 1.0, color=ORANGE, radius=0.07)
        self.play(FadeIn(sq1), FadeIn(sq2), FadeIn(d1), FadeIn(d2), run_time=0.8)

        c0 = cap("rotate(PI/2)", "绕自身中心，位置不变", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.play(Rotate(sq1, angle=PI), run_time=1.4)
        self.wait(0.6)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("rotate_about_origin(PI/2)",
                 "绕世界原点，整块位置跟着转", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(Rotate(sq2, angle=PI, about_point=ORIGIN), run_time=1.4)
        self.wait(0.8)
