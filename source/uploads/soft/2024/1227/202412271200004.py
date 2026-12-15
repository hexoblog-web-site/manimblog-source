# -*- coding: utf-8 -*-
"""ValueTracker + always_redraw：数值一变，图形和标签同帧更新。"""
import os
os.environ["PATH"] = os.pathsep.join([
    "D:/manim-tools/TinyTeX/TinyTeX/bin/windows", os.environ.get("PATH", "")])
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class TrackerLink(Scene):
    def construct(self):
        title = cn("五、ValueTracker 驱动图形", 25).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        axes = Axes(x_range=[-3, 3, 1], y_range=[0, 9, 2],
                    x_length=6.6, y_length=3.4,
                    axis_config={"include_numbers": True,
                                 "font_size": 17, "stroke_width": 2})
        axes.shift(LEFT * 2.2 + DOWN * 0.3)
        graph = axes.plot(lambda x: x ** 2, x_range=[-2.8, 2.8, 0.05],
                          color=BLUE_C, stroke_width=4)
        self.play(Create(axes), run_time=0.8)
        self.play(Create(graph), run_time=1.0)

        t = ValueTracker(-2.4)
        dot = always_redraw(lambda: Dot(
            axes.c2p(t.get_value(), t.get_value() ** 2),
            color=YELLOW, radius=0.13))
        vline = always_redraw(lambda: DashedLine(
            axes.c2p(t.get_value(), 0),
            axes.c2p(t.get_value(), t.get_value() ** 2),
            color=GREY_B, stroke_width=1.6, dash_length=0.1))
        label = always_redraw(lambda: mono(
            "x = %.2f" % t.get_value(), 16, YELLOW).next_to(dot, UP, buff=0.2))
        self.add(vline, dot, label)

        self.play(t.animate.set_value(2.4), run_time=2.8)
        self.play(t.animate.set_value(0.6), run_time=1.4)

        # 右侧说明
        info = VGroup(
            mono("t = ValueTracker(-2.4)", 15, TEAL_C),
            cn("可被动画的数值容器", 15, GREY_B),
            mono("t.animate.set_value(2.4)", 15, TEAL_C),
            cn("always_redraw 每帧重读 get_value", 15, GREY_B),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        info.shift(RIGHT * 4.4 + UP * 1.1)
        self.play(FadeIn(info), run_time=0.7)

        c0 = cap("always_redraw(lambda: Dot(axes.c2p(t, t**2)))",
                 "always_redraw 的对象用 add 上屏，别用 FadeIn", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
