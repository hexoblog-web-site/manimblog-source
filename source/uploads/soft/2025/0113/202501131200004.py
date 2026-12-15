# -*- coding: utf-8 -*-
"""RightAngle 是 Angle 的 elbow 封装：radius=length，quadrant 默认 (1,1)。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class RightAngleInternals(Scene):
    def construct(self):
        title = cn("RightAngle 其实是 Angle", 26).to_edge(UP, buff=0.26)
        line = Line(LEFT * 2.5, RIGHT * 2.5, color=BLUE_C)
        point = UP * 1.4 + RIGHT * 0.4
        foot = line.get_projection(point)
        perp = DashedLine(point, foot, color=RED, stroke_width=4)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(line), Create(perp), run_time=1.0)

        ra = RightAngle(line, perp, length=0.34, quadrant=(1, -1),
                        color=YELLOW, stroke_width=3)
        self.play(Create(ra), run_time=0.8)

        c0 = cap("RightAngle -> Angle(radius=length, elbow=True)",
                 "父类是 Angle，直角符号就是折成直角的弧", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("quadrant default (1,1)",
                 "不写 quadrant 时两个方向都取 end，角落在右上", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
