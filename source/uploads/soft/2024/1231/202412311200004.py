# -*- coding: utf-8 -*-
"""超出 y_range 不被裁剪：点全在，只是画到画面外。"""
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


class Overflow(Scene):
    def construct(self):
        title = cn("超出 y_range 不会被裁剪", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        axes = Axes(x_range=[-3, 3, 1], y_range=[-2, 2, 1],
                    x_length=7.6, y_length=3.4,
                    axis_config={"include_numbers": False, "stroke_width": 2})
        axes.shift(DOWN * 0.1)
        self.play(Create(axes), run_time=0.9)

        # y_range 边界用虚线标出来
        top = DashedLine(axes.c2p(-3, 2), axes.c2p(3, 2),
                         color=YELLOW, stroke_width=2,
                         dash_length=0.12)
        bot = DashedLine(axes.c2p(-3, -2), axes.c2p(3, -2),
                         color=YELLOW, stroke_width=2,
                         dash_length=0.12)
        tl = mono("y_range top", 14, YELLOW).next_to(top, UP, buff=0.12)
        self.play(Create(top), Create(bot), run_time=0.6)
        self.play(FadeIn(tl), run_time=0.3)

        g = axes.plot(lambda x: 1.6 * x, x_range=[-3, 3, 0.25],
                      color=ORANGE, stroke_width=4)
        self.play(Create(g), run_time=1.6)

        # 统计出界点
        ys = [p[1] for p in g.points]
        half = config.frame_height / 2
        c0 = cap("points = %d, max |y| = %.1f, frame half = %.1f"
                 % (len(g.points), max(max(ys), -min(ys)), half),
                 "点一个没少，曲线只是伸到画面外去了", ORANGE)
        self.play(FadeIn(c0), run_time=0.6)
        self.wait(2.2)
