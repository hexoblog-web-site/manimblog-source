# -*- coding: utf-8 -*-
"""坐标轴样式：x/y 各自配置覆盖 axis_config，箭头由 tip_shape 决定。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class AxisStyle(Scene):
    def construct(self):
        title = cn("坐标轴样式：颜色 / 线宽 / 箭头", 26).to_edge(
            UP, buff=0.26)
        a1 = Axes(x_range=[-5, 5, 1], y_range=[-3, 3, 1],
                  x_length=9, y_length=4.5,
                  x_axis_config={"color": RED, "stroke_width": 5},
                  y_axis_config={"color": BLUE, "stroke_width": 1.5},
                  axis_config={"include_numbers": True, "font_size": 20,
                               "numbers_with_elongated_ticks": [-3, 3]})
        a1.shift(DOWN * 0.3)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(a1), run_time=1.2)
        c0 = cap("x=RED width 5   y=BLUE width 1.5",
                 "x/y 专属配置覆盖 axis_config 的同名项")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        self.play(FadeOut(a1), run_time=0.4)
        a2 = Axes(x_range=[-5, 5, 1], y_range=[-3, 3, 1],
                  x_length=9, y_length=4.5,
                  x_axis_config={"color": RED, "tip_shape": StealthTip},
                  y_axis_config={"color": BLUE,
                                 "tip_shape": ArrowSquareTip},
                  axis_config={"include_numbers": True, "font_size": 20})
        a2.shift(DOWN * 0.3)
        self.play(FadeIn(a2), run_time=1.0)
        c1 = cap("tip_shape=StealthTip / ArrowSquareTip",
                 "tips=True 才末端带箭头；形状由 tip_shape 定", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c1), run_time=0.3)
        c2 = cap("stroke_width  line_width",
                 "0.22.1 认 stroke_width；line_width 不是有效参数",
                 TEAL_C)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.4)
