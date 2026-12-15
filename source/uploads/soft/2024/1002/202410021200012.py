# -*- coding: utf-8 -*-
"""c2p 与 p2c：坐标换屏幕点再换回，ax @ (x,y) 是同一件事。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CoordConvert(Scene):
    def construct(self):
        title = cn("c2p / p2c：坐标与屏幕点互换", 26).to_edge(
            UP, buff=0.26)
        ax = Axes(x_range=[-5, 5, 1], y_range=[-3, 3, 1],
                  x_length=9, y_length=4.5,
                  axis_config={"include_numbers": True, "font_size": 20})
        ax.shift(DOWN * 0.3)
        pt = ax.c2p(4, 2)
        lines = ax.get_lines_to_point(pt)
        dot = Dot(pt, color=YELLOW)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(ax), run_time=1.2)
        self.play(FadeIn(lines, dot), run_time=0.6)
        c0 = cap("ax.c2p(4, 2)", "把坐标 (4,2) 换算成屏幕上的点")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("ax.p2c(ax.c2p(4, 2))",
                 "得到 [4, 2]：往返一次正好还原", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c1), run_time=0.3)
        c2 = cap("ax @ (4, 2)",
                 "源码里 @ 等价于 c2p，还能一次传多个点", TEAL_C)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.4)
