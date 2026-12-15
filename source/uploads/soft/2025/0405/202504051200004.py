# -*- coding: utf-8 -*-
"""get_point_from_function 给的是原始点，不是画面点。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PointLookup(Scene):
    def construct(self):
        title = cn("取点：原始点还是画面点", 26).to_edge(UP, buff=0.26)
        ax = Axes(x_range=[-1.5, 1.5, 0.5], y_range=[0, 2.4, 0.5],
                  x_length=7.4, y_length=4.2, tips=False,
                  axis_config={"stroke_width": 2, "color": GREY_B})
        ax.shift(DOWN * 0.05)
        self.play(FadeIn(title), Create(ax), run_time=1.2)

        c1 = cap("ax.plot(f)", "先按坐标系画一条，点才有地方可落")
        big = ax.plot(lambda x: x ** 2, x_range=[-1.5, 1.5], color=YELLOW,
                      stroke_width=4)
        self.play(Create(big), FadeIn(c1), run_time=1.6)
        self.wait(0.6)

        c2 = cap("FunctionGraph(f)", "同一函数画在画面坐标：小一圈，浮在轴上")
        g = FunctionGraph(lambda x: x ** 2, x_range=[-1, 1],
                          color=TEAL, stroke_width=4)
        self.play(FadeOut(c1), Create(g), FadeIn(c2), run_time=1.7)
        self.wait(0.7)

        c3 = cap("g.get_point_from_function(1)", "返回 (1, 1, 0)，直接画就落在小图上")
        p_raw = g.get_point_from_function(1.0)
        dot_raw = Dot(p_raw, radius=0.085, color=RED)
        lab_raw = mono("(1, 1, 0)", 19, RED).next_to(dot_raw, RIGHT, buff=0.14)
        self.play(FadeOut(c2), FadeIn(c3), GrowFromCenter(dot_raw),
                  FadeIn(lab_raw), run_time=0.9)
        self.wait(0.9)

        c4 = cap("ax.c2p(1, 1)", "同一个值过一遍映射，才落回坐标系那条曲线上")
        dot_ok = Dot(ax.c2p(1, 1), radius=0.085, color=GREEN)
        lab_ok = mono("c2p(1, 1)", 19, GREEN).next_to(dot_ok, LEFT, buff=0.14)
        self.play(FadeOut(c3), GrowFromCenter(dot_ok), FadeIn(lab_ok),
                  FadeIn(c4), run_time=0.9)
        self.wait(1.6)
