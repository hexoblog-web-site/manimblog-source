# -*- coding: utf-8 -*-
"""标签跟着点走：dot 与 label 都用 always_redraw，每帧同步重画。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class LabelFollowsDot(Scene):
    def construct(self):
        title = cn("标签跟着点走：always_redraw 同步重画", 26).to_edge(
            UP, buff=0.26)
        axes = Axes(x_range=[-3, 3, 1], y_range=[-3, 4, 1],
                    x_length=10, y_length=6)
        graph = axes.plot(lambda x: x**2 - 3, x_range=[-2.2, 2.2],
                          color=BLUE)
        x = ValueTracker(-2.2)
        dot = always_redraw(lambda: Dot(
            axes.c2p(x.get_value(), x.get_value()**2 - 3), color=YELLOW))
        label = always_redraw(lambda: mono("P", 22, TEAL_C).move_to(
            dot.get_center()).shift(0.32 * UP))
        self.add(axes, graph, title)
        self.play(FadeIn(dot), FadeIn(label), run_time=0.5)
        c0 = cap("always_redraw(lambda: Dot(...))",
                 "源码每帧 func() 再 become，点位置实时刷新")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("label: mono('P').next_to(dot, UP)",
                 "标签同样用 always_redraw，永远贴着点", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(x.animate.set_value(2.2), run_time=4, rate_func=linear)
        self.wait(1.2)
        self.play(FadeOut(c1), run_time=0.3)
