# -*- coding: utf-8 -*-
"""过线外一点作垂线：get_projection 求垂足，DashedLine 连线，RightAngle 标直角。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PerpendicularBasic(Scene):
    def construct(self):
        title = cn("过线外一点作垂线", 26).to_edge(UP, buff=0.26)
        line = Line(LEFT * 2.5, RIGHT * 2.5, color=BLUE_C)
        point = UP * 1.4 + RIGHT * 0.6
        foot = line.get_projection(point)
        perp = DashedLine(point, foot, color=RED, stroke_width=4)
        dot = Dot(point, color=GREEN, radius=0.1)
        foot_dot = Dot(foot, color=YELLOW, radius=0.07)
        ra = RightAngle(line, perp, length=0.32, quadrant=(1, -1),
                        color=YELLOW, stroke_width=3)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(line), FadeIn(dot), run_time=0.9)
        c0 = cap("foot = line.get_projection(point)",
                 "先把外点投影到直线上，得到垂足", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.play(FadeIn(foot_dot), Create(perp), run_time=1.0)
        self.wait(1.0)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("RightAngle(line, perp, quadrant=(1,-1))",
                 "直角标记：quadrant 选线段的正/负方向", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(Create(ra), run_time=0.8)
        self.wait(1.6)
