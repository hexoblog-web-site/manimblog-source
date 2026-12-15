# -*- coding: utf-8 -*-
"""to_edge 和 to_corner 是贴着画面边框摆，buff 从边框量。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class EdgeCorner(Scene):
    def construct(self):
        title = cn("to_edge 贴边，to_corner 贴角", 26).to_edge(UP, buff=0.3)
        sq = Square(side_length=1.1, color=TEAL, fill_opacity=0.3)
        frame_line = Rectangle(width=config.frame_width - 0.1,
                             height=config.frame_height - 0.1,
                             color=GREY_D, stroke_width=1.5)
        self.play(FadeIn(title), Create(sq), FadeIn(frame_line), run_time=0.9)

        c1 = cap("to_edge(UP)", "只挪上下这一维，左右位置原样保留")
        self.play(FadeIn(c1), run_time=0.4)
        self.play(sq.animate.to_edge(UP), run_time=1.3)
        self.wait(0.9)

        c2 = cap("to_corner(UR)", "角是两维一起贴，右上角留 0.5 的边距")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(sq.animate.to_corner(UR), run_time=1.4)
        self.wait(0.9)

        c3 = cap("to_edge(LEFT, buff=0)", "边距传 0，边缘就压在画面上")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(sq.animate.to_edge(LEFT, buff=0), run_time=1.4)
        self.wait(1.0)

        c4 = cap("center()", "回中心只要一句，内部就是 shift 回去")
        self.play(FadeOut(c3), FadeIn(c4), run_time=0.3)
        self.play(sq.animate.center(), run_time=1.3)
        self.wait(1.2)
