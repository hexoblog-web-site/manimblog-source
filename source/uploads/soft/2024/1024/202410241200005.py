# -*- coding: utf-8 -*-
"""动点跟着函数走：ValueTracker 驱动 c2p，always_redraw 每帧重画点。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ValueTrackerGraph(Scene):
    def construct(self):
        title = cn("动点跟着函数走：ValueTracker + c2p", 26).to_edge(
            UP, buff=0.26)
        axes = Axes(x_range=[-3, 3, 1], y_range=[-3, 4, 1],
                    x_length=10, y_length=6)
        graph = axes.plot(lambda x: x**2 - 3, x_range=[-2.2, 2.2],
                          color=BLUE)
        x = ValueTracker(-2.2)
        dot = always_redraw(lambda: Dot(
            axes.c2p(x.get_value(), x.get_value()**2 - 3), color=YELLOW))
        self.add(axes, graph, title)
        self.play(FadeIn(dot), run_time=0.5)
        c0 = cap("x = ValueTracker(-2.2)",
                 "真实参数名是 value，不是 initial_value")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("axes.c2p(x.get_value(), x.get_value()**2-3)",
                 "c2p 把坐标变成屏幕点，dot 跟着 x 走", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(x.animate.set_value(2.2), run_time=4, rate_func=linear)
        self.wait(1.2)
        self.play(FadeOut(c1), run_time=0.3)
