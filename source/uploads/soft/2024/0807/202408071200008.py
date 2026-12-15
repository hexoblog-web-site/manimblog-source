# -*- coding: utf-8 -*-
"""Exclusion：对称差，两片都留、交叠挖空，结果是两条子路径。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def head(en, zh, size=36, color=BLUE_B):
    return VGroup(mono(en, size, color), cn(zh, size - 3)).arrange(
        RIGHT, buff=0.3).to_edge(UP, buff=0.34)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.22)


class ExclusionDemo(Scene):
    def construct(self):
        title = head("Exclusion", "异或：两块都留")
        sub = cn("两个图形各留一份，只把重叠的那块减掉", 21, GREY_A)
        sub.next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), run_time=0.7)
        self.play(FadeIn(sub, shift=DOWN * 0.1), run_time=0.5)

        a = Circle(radius=1.15, color=BLUE, fill_opacity=0.16,
                   stroke_width=5).move_to([-3.95, 0.0, 0])
        b = Circle(radius=1.15, color=YELLOW, fill_opacity=0.16,
                   stroke_width=5).move_to([-2.35, 0.0, 0])
        la = mono("A", 24, BLUE).next_to(a, UL, buff=0.06)
        lb = mono("B", 24, YELLOW).next_to(b, UR, buff=0.06)
        self.play(Create(a), run_time=0.7)
        self.play(Create(b), FadeIn(la), FadeIn(lb), run_time=0.8)
        self.wait(0.3)

        res = Exclusion(a, b, color=ORANGE, fill_opacity=0.8,
                        stroke_width=5).move_to([2.9, 0.0, 0])
        arrow = Arrow([-0.95, 0.0, 0], [0.75, 0.0, 0], buff=0.12,
                      color=GREY_B, stroke_width=3,
                      max_tip_length_to_length_ratio=0.14)
        self.play(GrowArrow(arrow), run_time=0.6)
        self.play(FadeIn(res), run_time=1.0)
        box = SurroundingRectangle(res, color=GREY_B, buff=0.18,
                                   stroke_width=2, stroke_opacity=0.7)
        self.play(Create(box), run_time=0.7)

        c0 = cap("Exclusion(A, B, fill_opacity=0.8)",
                 "月牙形的两片都留下，中间重叠被减掉")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("len(res.get_subpaths()) == 2",
                 "外框跨过两个圆，比单独一个 A 更宽", ORANGE)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.2)
