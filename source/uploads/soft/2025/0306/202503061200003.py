# -*- coding: utf-8 -*-
"""next_to 的 buff 从两个对象的关键边量起，不是从中心量。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class NextToBuff(Scene):
    def construct(self):
        title = cn("buff 量的是两条边之间的距离", 26).to_edge(UP, buff=0.3)
        sq = Square(side_length=2.0, color=BLUE_C, fill_opacity=0.22)
        sq.shift(LEFT * 3.6 + DOWN * 0.4)
        self.play(FadeIn(title), Create(sq), run_time=0.9)

        c0s = Circle(radius=0.42, color=YELLOW, fill_opacity=0.3).move_to(
            LEFT * 6.0 + UP * 1.6)
        c1s = Circle(radius=0.42, color=TEAL, fill_opacity=0.3).move_to(
            LEFT * 6.0 + UP * 0.2)
        c2s = Circle(radius=0.42, color=ORANGE, fill_opacity=0.3).move_to(
            LEFT * 6.0 + DOWN * 1.3)

        c1 = cap("next_to(sq, RIGHT, buff=0.15)", "第一个贴得很近，间隙 0.15")
        self.play(FadeIn(c1), Create(c0s), run_time=0.8)
        self.play(c0s.animate.next_to(sq, RIGHT, buff=0.15), run_time=1.0)
        self.wait(0.9)

        c2 = cap("buff=0.65", "间隙加倍，圆心也跟着往外走")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(Create(c1s), run_time=0.7)
        self.play(c1s.animate.next_to(sq, RIGHT, buff=0.65), run_time=1.1)
        self.wait(0.9)

        c3 = cap("next_to(sq, UR, buff=0.3)", "换方向，间隙改从角上量")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(Create(c2s), run_time=0.7)
        self.play(c2s.animate.next_to(sq, UR, buff=0.3), run_time=1.2)
        self.wait(1.2)
