# -*- coding: utf-8 -*-
"""支3：alpha=1 走快速路径直接返回 points[-1]，不走贝塞尔求长。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class EndpointFastPath(Scene):
    def construct(self):
        title = cn("alpha=1 的特殊处理：直接取最后一个点", 26).to_edge(
            UP, buff=0.26)
        curve = Arc(radius=2.2, start_angle=PI, angle=PI, color=BLUE_C)
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(curve), run_time=1.5)

        end = curve.get_end()
        start = curve.get_start()
        d_end = Dot(end, color=YELLOW_C, radius=0.1)
        d_start = Dot(start, color=TEAL_C, radius=0.08)
        self.play(FadeIn(d_end), FadeIn(d_start), run_time=0.5)
        lbl_end = mono("alpha=1 -> points[-1]", 17, YELLOW_C).next_to(
            end, DOWN, buff=0.25)
        lbl_start = mono("alpha=0", 17, TEAL_C).next_to(
            start, DOWN, buff=0.25)
        self.play(FadeIn(lbl_end), FadeIn(lbl_start), run_time=0.5)
        c0 = cap("if alpha == 1: return self.points[-1]",
                 "源码短路，不遍历曲线求弧长", YELLOW_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("else: get_curve_functions_with_lengths()",
                 "中间点才逐段求长、按比例落到贝塞尔曲线上", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.7)
