# -*- coding: utf-8 -*-
"""Difference：subject 减去 clip，只看两条路径围出的区域。"""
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


class DifferenceDemo(Scene):
    def construct(self):
        title = head("Difference", "减法：挖掉重叠部分")
        sub = cn("被减图形减去切割图形，只保留剩下的部分", 21, GREY_A)
        sub.next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), run_time=0.7)
        self.play(FadeIn(sub, shift=DOWN * 0.1), run_time=0.5)

        a = Square(side_length=3.0, color=BLUE, fill_opacity=0.16,
                   stroke_width=5).move_to([-3.6, 0.0, 0])
        b = Circle(radius=1.1, color=YELLOW, fill_opacity=0.16,
                   stroke_width=5).move_to([-2.1, 0.0, 0])
        la = mono("A", 24, BLUE).next_to(a, LEFT, buff=0.16)
        lb = mono("B", 24, YELLOW).next_to(b, UR, buff=0.06)
        self.play(Create(a), run_time=0.8)
        self.play(Create(b), FadeIn(la), FadeIn(lb), run_time=0.9)
        self.wait(0.4)

        res = Difference(a, b, color=GREEN, fill_opacity=0.78,
                         stroke_width=5).move_to([3.2, 0.0, 0])
        arrow = Arrow([-0.85, 0.0, 0], [1.05, 0.0, 0], buff=0.12,
                      color=GREY_B, stroke_width=3,
                      max_tip_length_to_length_ratio=0.14)
        self.play(GrowArrow(arrow), run_time=0.7)
        self.play(FadeIn(res), run_time=1.0)

        c0 = cap("Difference(subject, clip)",
                 "第一个参数是被减图形，第二个负责挖洞")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("color=GREEN, fill_opacity=0.78",
                 "结果是全新图形，交叠处已经空出来了")
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.2)
