# -*- coding: utf-8 -*-
"""NumberPlane 继承 Axes：铺满画面的网格，仍能用 c2p 找交点。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class NumberPlaneGrid(Scene):
    def construct(self):
        title = cn("NumberPlane：带网格的坐标平面", 26).to_edge(
            UP, buff=0.26)
        plane = NumberPlane(
            x_range=[-5, 5, 1], y_range=[-3, 3, 1],
            x_length=9, y_length=4.5,
            background_line_style={"stroke_color": BLUE_D,
                                   "stroke_width": 1.5,
                                   "stroke_opacity": 0.7},
            faded_line_ratio=2)
        plane.shift(DOWN * 0.3)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(plane), run_time=1.4)
        c0 = cap("NumberPlane(x_range=[-5,5,1], ...)",
                 "源码里 NumberPlane 继承 Axes，也有 c2p")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        dot = Dot(plane.c2p(2, 3), color=YELLOW)
        self.play(FadeIn(dot), run_time=0.5)
        c1 = cap("plane.c2p(2, 3)", "坐标 (2,3) 落在网格交点上", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c1), run_time=0.3)
        c2 = cap("background_line_style / faded_line_ratio",
                 "控制网格颜色线宽与淡线密度", TEAL_C)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.4)
