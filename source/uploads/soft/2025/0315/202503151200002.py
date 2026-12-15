# -*- coding: utf-8 -*-
"""粗描边压在填充上面还是下面：0.22.1 用 background 而不是 behind。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class StrokeBehind(Scene):
    def construct(self):
        title = cn("描边越粗，越要管它压在哪里", 26).to_edge(UP, buff=0.26)
        left = (Square(side_length=2.6).set_fill(BLUE, 1)
                .set_stroke(RED, 28).move_to(LEFT * 3.6))
        right = (Square(side_length=2.6).set_fill(BLUE, 1).set_stroke(width=0)
                 .set_stroke(RED, 28, background=True).move_to(RIGHT * 3.6))
        self.play(FadeIn(title), Create(left), Create(right), run_time=1.6)

        l1 = mono("stroke on top", 18, GREY_B).next_to(left, DOWN, buff=0.4)
        l2 = mono("stroke behind", 18, GREY_B).next_to(right, DOWN, buff=0.4)
        self.play(FadeIn(l1), FadeIn(l2), run_time=0.5)

        c1 = cap("set_fill(BLUE, 1).set_stroke(RED, 28)", "描边骑在轮廓上，内侧吃掉一圈蓝")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.6)

        c2 = cap("set_stroke(RED, 28, background=True)", "改画到填充后面，蓝面就完整了")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(Indicate(right, scale_factor=1.05), run_time=1.4)
        self.wait(1.2)

        c3 = cap("set_stroke(..., behind=True)", "这个关键字在 0.22.1 上直接抛 TypeError")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.wait(1.6)
