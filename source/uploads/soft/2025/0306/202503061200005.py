# -*- coding: utf-8 -*-
"""align_to 只动一个维度，其余坐标原样保留。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class AlignTo(Scene):
    def construct(self):
        title = cn("align_to 只动一个方向", 26).to_edge(UP, buff=0.3)
        sq = Square(side_length=1.4, color=BLUE_C, fill_opacity=0.25)
        sq.move_to(LEFT * 3.4 + UP * 1.6)
        tri = Triangle().scale(1.4).set_color(TEAL_C).set_fill(TEAL_C, 0.25)
        tri.move_to(RIGHT * 2.6 + DOWN * 0.9)
        self.play(FadeIn(title), Create(sq), Create(tri), run_time=1.1)

        c1 = cap("align_to(tri, UP)", "顶边对齐，左右一步都没挪")
        self.play(FadeIn(c1), run_time=0.4)
        self.play(sq.animate.align_to(tri, UP), run_time=1.4)
        y = tri.get_top()[1]
        guide = DashedLine(LEFT * 6.6 + UP * y, RIGHT * 6.6 + UP * y,
                           color=GREY_B, dash_length=0.16)
        self.play(Create(guide), run_time=0.7)
        self.wait(0.9)

        c2 = cap("align_to(ORIGIN, LEFT)", "对齐点也行，把左边缘拉到 x = 0")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(sq.animate.align_to(ORIGIN, LEFT), run_time=1.4)
        vline = DashedLine(UP * 3.6, DOWN * 3.6, color=GREY_B, dash_length=0.16)
        self.play(Create(vline), run_time=0.7)
        self.wait(1.0)

        c3 = cap("align_to(tri, DOWN)", "换方向，这次对的是下边")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(sq.animate.align_to(tri, DOWN), run_time=1.4)
        self.wait(1.2)
