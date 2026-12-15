# -*- coding: utf-8 -*-
"""MoveAlongPath：按弧长比例取点，不会穿拐角。"""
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


class AlongPath(Scene):
    def construct(self):
        title = cn("二、MoveAlongPath 沿路径走", 25).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        # L 形路径：先水平再竖直
        p0 = LEFT * 6.2 + DOWN * 1.5
        p1 = LEFT * 3.4 + DOWN * 1.5
        p2 = p1 + UP * 3.0
        path = VMobject(color=TEAL_C, stroke_width=5)
        path.set_points_as_corners([p0, p1, p2])
        self.play(Create(path), run_time=1.0)

        # 直接线性插值的捷径
        shortcut = DashedLine(p0, p2, color=RED, stroke_width=2,
                              dash_length=0.12)
        sl = mono("linear shortcut", 14, RED).next_to(shortcut, RIGHT, buff=0.18)
        self.play(Create(shortcut), FadeIn(sl), run_time=0.7)

        dot = Dot(p0, color=YELLOW, radius=0.14)
        self.play(FadeIn(dot, scale=0.5), run_time=0.3)
        self.play(MoveAlongPath(dot, path), run_time=2.6)
        self.wait(0.4)

        c0 = cap("move_to(path.point_from_proportion(rate_func(a)))",
                 "每帧按弧长比例取点，所以会老老实实拐弯", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
