# -*- coding: utf-8 -*-
"""两种驱动对比：c2p 按 x 坐标走，point_from_proportion 按弧长走。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ProportionVsValue(Scene):
    def construct(self):
        title = cn("两种驱动：x 坐标 vs 弧长比例", 26).to_edge(
            UP, buff=0.26)
        axes = Axes(x_range=[-3, 3, 1], y_range=[-3, 4, 1],
                    x_length=9, y_length=5.5)
        graph = axes.plot(lambda x: x**2 - 3, x_range=[-2.2, 2.2],
                          color=BLUE)
        a = ValueTracker(-2.2)
        b = ValueTracker(0)
        dot_x = always_redraw(lambda: Dot(
            axes.c2p(a.get_value(), a.get_value()**2 - 3), color=YELLOW))
        dot_s = always_redraw(lambda: Dot(
            graph.point_from_proportion(b.get_value()), color=TEAL_C))
        self.add(axes, graph, title)
        self.play(FadeIn(dot_x), FadeIn(dot_s), run_time=0.5)
        c0 = cap("c2p(x, f(x))  vs  point_from_proportion(t)",
                 "前者按 x 匀速，后者按弧长匀速")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        self.play(a.animate.set_value(2.2), b.animate.set_value(1),
                  run_time=4, rate_func=linear)
        c1 = cap("point(t) != c2p(x, f(x)) at mid",
                 "中点不重合：弧长不等于 x 间距", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(c1), run_time=0.3)
