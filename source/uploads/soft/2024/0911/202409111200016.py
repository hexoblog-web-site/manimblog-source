# -*- coding: utf-8 -*-
"""CurvedArrow 继承 ArcBetweenPoints：angle 默认 TAU/4，正角逆时针走。"""
import numpy as np
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ArcArrows(Scene):
    def construct(self):
        title = cn("CurvedArrow：真正管弯曲的是 angle", 26)
        self.play(FadeIn(title.to_edge(UP, buff=0.26)), run_time=0.5)
        a0 = CurvedArrow(np.array([-3.2, 1.7, 0]), np.array([-0.5, 1.7, 0]),
                         color=BLUE_C)
        a1 = CurvedArrow(np.array([0.5, 1.7, 0]), np.array([3.2, 1.7, 0]),
                         angle=-TAU / 4, color=GREEN_C)
        a2 = CurvedArrow(np.array([-3.2, -0.6, 0]), np.array([-0.5, -0.6, 0]),
                         angle=PI, color=ORANGE)
        a3 = CurvedDoubleArrow(np.array([0.5, -0.6, 0]),
                               np.array([3.2, -0.6, 0]), color=TEAL_C)
        tags = VGroup(
            mono("default", 15, BLUE_C).move_to([-1.85, 1.28, 0]),
            mono("angle=-TAU/4", 15, GREEN_C).move_to([1.85, 1.16, 0]),
            mono("angle=PI", 15, ORANGE).move_to([-1.85, -0.18, 0]),
            mono("double", 15, TEAL_C).move_to([1.85, -0.18, 0]),
        )
        self.play(Create(a0), Create(a2), run_time=1.2)
        self.play(Create(a1), Create(a3), FadeIn(tags), run_time=1.2)
        c0 = cap("CurvedArrow(A, B, angle=TAU/4)",
                 "默认只弯四分之一圆弧，弧向行进方向右侧凸")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(2.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("angle=-TAU/4", "角度取负，弧立刻翻到另一侧", TEAL_C)
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(2.0)
        self.play(FadeOut(c1), run_time=0.3)
        c2 = cap("angle=PI", "给到 180 度就是半圆，弦长不变弯得更狠")
        self.play(FadeIn(c2), run_time=0.4)
        self.wait(2.0)
        self.play(FadeOut(c2), run_time=0.3)
        c3 = cap("CurvedDoubleArrow(A, B)", "两端各一个箭头，angle 规则完全一样",
                 TEAL_C)
        self.play(FadeIn(c3), run_time=0.4)
        self.wait(2.2)
