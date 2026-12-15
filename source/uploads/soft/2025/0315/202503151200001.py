# -*- coding: utf-8 -*-
"""fill_opacity 的阶梯：0 到 1 之间只是叠了一层透明。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class OpacityLadder(Scene):
    def construct(self):
        title = cn("五个圆，只改一个数", 26).to_edge(UP, buff=0.26)
        vals = [0.0, 0.25, 0.5, 0.75, 1.0]
        # 背景条：半透明的效果要压在东西上才看得出来
        bar = Rectangle(width=12.6, height=1.2, fill_color=GREY_D,
                        fill_opacity=1, stroke_width=0).move_to(DOWN * 0.1)
        dots = VGroup(*[Circle(radius=0.82, color=TEAL, stroke_width=3)
                        .set_fill(TEAL, op).move_to(
                            LEFT * 5 + RIGHT * 2.5 * i + DOWN * 0.1)
                        for i, op in enumerate(vals)])
        self.play(FadeIn(title), FadeIn(bar), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.15),
                  run_time=1.6)

        labs = VGroup(*[mono("%.2f" % v, 18, GREY_B).next_to(d, DOWN, buff=0.3)
                        for v, d in zip(vals, dots)])
        self.play(FadeIn(labs), run_time=0.5)

        c1 = cap("set_fill(TEAL, opacity=0.00)", "最左边和没填一样，但对象还在")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.6)

        c2 = cap("set_fill(TEAL, opacity=0.50)", "中间这层能透出底色，描边不跟着变")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(Indicate(dots[2], scale_factor=1.1), run_time=1.2)
        self.wait(1.0)

        c3 = cap("fill_opacity", "描边要透明，得单独写 stroke_opacity")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(Indicate(dots[1], scale_factor=1.1), run_time=1.2)
        self.wait(1.4)
