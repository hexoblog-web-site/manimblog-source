# -*- coding: utf-8 -*-
"""animate.move_to：把方法调用变成补间动画。"""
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


class MoveToBasic(Scene):
    def construct(self):
        title = cn("一、animate.move_to 补间移动", 25).to_edge(
            UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        start, end = LEFT * 4.2 + DOWN * 0.2, RIGHT * 4.2 + UP * 0.6
        track = DashedLine(start, end, color=GREY_B, stroke_width=2,
                           dash_length=0.14)
        s_dot = Dot(start, color=BLUE_C, radius=0.09)
        e_dot = Dot(end, color=GREEN_C, radius=0.09)
        s_lab = mono("start", 14, BLUE_C).next_to(s_dot, DOWN, buff=0.18)
        e_lab = mono("end", 14, GREEN_C).next_to(e_dot, UP, buff=0.18)
        self.play(Create(track), run_time=0.6)
        self.play(FadeIn(s_dot), FadeIn(s_lab), FadeIn(e_dot), FadeIn(e_lab),
                  run_time=0.6)

        dot = Dot(start, color=YELLOW, radius=0.17)
        self.play(FadeIn(dot, scale=0.5), run_time=0.4)
        self.play(dot.animate.move_to(end), run_time=1.8)

        c0 = cap("dot.animate.move_to(end)",
                 "animate 把方法调用转成补间，起止状态自动插值", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
