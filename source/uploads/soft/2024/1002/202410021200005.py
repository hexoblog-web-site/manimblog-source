# -*- coding: utf-8 -*-
"""基本坐标系：x_range 步长决定刻度，右端点与原点默认不画。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BasicAxes(Scene):
    def construct(self):
        title = cn("基本坐标系：x_range / y_range", 26).to_edge(
            UP, buff=0.26)
        axes = Axes(x_range=[-5, 5, 1], y_range=[-3, 3, 1],
                    x_length=9, y_length=4.5,
                    axis_config={"include_numbers": True, "font_size": 20})
        axes.shift(DOWN * 0.3)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(axes), run_time=1.2)
        c0 = cap("x_range=[-5, 5, 1]  y_range=[-3, 3, 1]",
                 "第三个值是步长：每隔 1 画一根刻度")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("get_tick_range()",
                 "实测 -5..-1 与 1..4：右端点 5 与原点 0 不画",
                 TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c1), run_time=0.3)
        c2 = cap("x_length=9  y_length=4.5",
                 "屏幕长度；不传时默认 12 与 6", TEAL_C)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.4)
