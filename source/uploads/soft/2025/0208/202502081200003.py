# -*- coding: utf-8 -*-
"""start_angle 决定从哪起笔；正负 angle 决定扫向。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ArcStart(Scene):
    def construct(self):
        title = cn("起始角与扫描方向", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        axes_l = Axes(x_range=[-1.5, 1.5, 0.5], y_range=[-1.5, 1.5, 0.5],
                      x_length=5, y_length=5,
                      axis_config={"stroke_opacity": 0.4}).shift(LEFT * 3.3)
        axes_r = Axes(x_range=[-1.5, 1.5, 0.5], y_range=[-1.5, 1.5, 0.5],
                      x_length=5, y_length=5,
                      axis_config={"stroke_opacity": 0.4}).shift(RIGHT * 3.4)
        arc1 = Arc(radius=1.1, start_angle=0, angle=PI / 2,
                   color=BLUE_C, stroke_width=5).shift(LEFT * 3.3)
        self.play(Create(axes_l), Create(axes_r), Create(arc1), run_time=1.2)

        c0 = cap("start_angle = 0, angle = PI/2",
                 "从 +X 起笔，逆时针扫到 +Y", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.3)
        self.play(FadeOut(c0), run_time=0.3)

        arc2 = Arc(radius=1.1, start_angle=PI / 4, angle=PI / 2,
                   color=TEAL_C, stroke_width=5).shift(LEFT * 3.3)
        arc3 = Arc(radius=1.1, start_angle=0, angle=-PI / 2,
                   color=ORANGE, stroke_width=5).shift(RIGHT * 3.4)
        self.play(Transform(arc1, arc2), FadeIn(arc3), run_time=1.4)

        c1 = cap("start_angle = PI/4  /  angle = -PI/2",
                 "起始角平移起笔点，负角改为顺时针", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
