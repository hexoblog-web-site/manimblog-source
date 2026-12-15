# -*- coding: utf-8 -*-
"""采样点数由 x_range 第三步长决定：点数 = (max-min)/step * 4。"""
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


class SamplePoints(Scene):
    def construct(self):
        title = cn("采样点数由 x_range 步长决定", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        specs = [(1.0, "step 1.0", 24, BLUE_C, 1.6),
                 (0.5, "step 0.5", 48, TEAL_C, 0.0),
                 (0.1, "step 0.1", 240, ORANGE, -1.6)]
        axes = Axes(x_range=[-PI, PI, 1], y_range=[-1.2, 1.2, 0.5],
                    x_length=4.6, y_length=1.2,
                    axis_config={"include_numbers": False, "stroke_width": 2,
                                 "tip_width": 0.0, "tip_height": 0.0})
        axes.shift(LEFT * 3.1)
        self.play(Create(axes), run_time=0.8)

        rows = VGroup()
        for step, label, n, col, y in specs:
            a = axes.copy().shift(UP * y)
            g = a.plot(lambda x: np.sin(x), x_range=[-PI, PI, step],
                       color=col, stroke_width=3)
            rows.add(VGroup(a, g))
        self.play(*[Create(r[0]) for r in rows], run_time=1.0)
        self.play(*[Create(r[1]) for r in rows], run_time=1.4)

        tags = VGroup()
        for (step, label, n, col, y) in specs:
            tags.add(mono(label, 15, col).shift(
                LEFT * 5.9 + UP * (y + 0.55)))
            tags.add(mono("%d pts" % n, 15, col).shift(
                RIGHT * 4.4 + UP * y))
        self.play(FadeIn(tags), run_time=0.6)

        # 底部公式
        f1 = mono("points = (max-min)/step * 4", 18, YELLOW)
        f1.shift(DOWN * 2.35)
        f2 = cn("每段贝塞尔曲线固定 4 个点", 16, GREY_B)
        f2.next_to(f1, DOWN, buff=0.2)
        self.play(FadeIn(f1), run_time=0.5)
        self.play(FadeIn(f2), run_time=0.4)

        c0 = cap("x_range=[x_min, x_max, step]",
                 "只给两个数时，步长取轴刻度除以 10，默认出 240 点", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.2)
