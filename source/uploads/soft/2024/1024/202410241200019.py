# -*- coding: utf-8 -*-
"""留下轨迹：TracedPath 把动点每一帧的位置连成一条线。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SineTrace(Scene):
    def construct(self):
        title = cn("留下轨迹：正弦路径上的动点", 26).to_edge(
            UP, buff=0.26)
        axes = Axes(x_range=[-3.2, 3.2, 1], y_range=[-2, 2, 1],
                    x_length=11, y_length=4.5)
        wave = axes.plot(lambda x: np.sin(x), x_range=[-3, 3],
                         color=BLUE)
        t = ValueTracker(-3)
        dot = always_redraw(lambda: Dot(
            axes.c2p(t.get_value(), np.sin(t.get_value())), color=YELLOW))
        trail = TracedPath(dot.get_center, stroke_color=YELLOW,
                           stroke_width=4)
        self.add(axes, wave, title, trail, dot)
        self.play(FadeIn(wave), run_time=0.8)
        c0 = cap("axes.plot(lambda x: np.sin(x))",
                 "plot 接收 callable，返回 ParametricFunction")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("TracedPath(dot.get_center)",
                 "把每帧的点连成轨迹，自动留在画面上", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(t.animate.set_value(3), run_time=4, rate_func=linear)
        self.wait(1.5)
        self.play(FadeOut(c1), run_time=0.3)
