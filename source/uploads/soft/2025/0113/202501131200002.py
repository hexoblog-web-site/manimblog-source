# -*- coding: utf-8 -*-
"""斜线也照做：投影方向随直线变，垂足到点的连线始终垂直。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class TiltedLine(Scene):
    def construct(self):
        title = cn("直线倾斜，垂线跟着转", 26).to_edge(UP, buff=0.26)
        line = Line(LEFT * 2.5, UP * 2.5, color=BLUE_C)
        point = UP * 1.2 + RIGHT * 1.0
        foot = line.get_projection(point)
        perp = DashedLine(point, foot, color=RED, stroke_width=4)
        ra = RightAngle(line, perp, length=0.3, quadrant=(1, -1),
                        color=YELLOW, stroke_width=3)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(line), FadeIn(Dot(point, color=GREEN)), run_time=0.9)

        c0 = cap("line = Line(LEFT*2.5, UP*2.5)",
                 "直线方向变了，投影方向随之改变", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.play(FadeIn(Dot(foot, color=YELLOW)), Create(perp),
                  Create(ra), run_time=1.1)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("dot(point-foot, line.vect) = 0",
                 "探针实测点积为 0，垂线确实垂直于直线", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
