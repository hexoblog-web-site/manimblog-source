# -*- coding: utf-8 -*-
"""use_smoothing 改的是贝塞尔手柄，不是采样点个数。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SmoothSwitch(Scene):
    def construct(self):
        title = cn("同样的八个采样点，两种连法", 26).to_edge(UP, buff=0.26)
        step = TAU / 8

        def circle(t):
            return np.array([np.cos(t), np.sin(t), 0.0])

        raw = ParametricFunction(circle, t_range=(0, TAU, step),
                                 use_smoothing=False, color=ORANGE,
                                 stroke_width=3).scale(1.25).shift(LEFT * 2.9)
        smooth = ParametricFunction(circle, t_range=(0, TAU, step),
                                    color=TEAL, stroke_width=3)
        smooth.scale(1.25).shift(RIGHT * 2.9)

        lraw = VGroup(mono("use_smoothing=False", 18, ORANGE),
                      cn("点对点连直线，八个尖角", 16, ORANGE)).arrange(
                          DOWN, buff=0.06).move_to(LEFT * 2.9 + DOWN * 2.05)
        lsm = VGroup(mono("use_smoothing=True", 18, TEAL),
                     cn("重算手柄，圆滑但点数不变", 16, TEAL)).arrange(
                         DOWN, buff=0.06).move_to(RIGHT * 2.9 + DOWN * 2.05)

        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(raw), FadeIn(lraw), run_time=1.6)
        self.play(Create(smooth), FadeIn(lsm), run_time=1.6)
        c0 = cap("len(raw.points) == len(smooth.points)",
                 "平滑只改手柄位置，采样点一个没多", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.1)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("use_smoothing=True  (default)",
                 "点太疏时，平滑会把尖角吹圆", TEAL)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c1), FadeOut(title), run_time=0.5)
