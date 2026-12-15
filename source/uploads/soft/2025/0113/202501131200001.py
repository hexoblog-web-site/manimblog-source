# -*- coding: utf-8 -*-
"""get_projection 不 clamp：线外远点的垂足落在线段延长线上。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ProjectionBeyond(Scene):
    def construct(self):
        title = cn("垂足会落到线段外面", 26).to_edge(UP, buff=0.26)
        seg = Line(LEFT * 2, RIGHT * 2, color=BLUE_C)
        ext_left = Line(LEFT * 3.4, LEFT * 2, color=GREY_B,
                        stroke_width=2).set_stroke(opacity=0.6)
        ext_right = Line(RIGHT * 2, RIGHT * 3.4, color=GREY_B,
                         stroke_width=2).set_stroke(opacity=0.6)
        point = RIGHT * 3.0 + UP * 1.5
        foot = seg.get_projection(point)
        perp = DashedLine(point, foot, color=RED, stroke_width=4)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(seg), FadeIn(ext_left), FadeIn(ext_right),
                  FadeIn(Dot(point, color=GREEN)), run_time=0.9)

        c0 = cap("get_projection(point) = [3, 0, 0]",
                 "投影到无限直线上，不夹到线段范围", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.play(Create(perp), FadeIn(Dot(foot, color=YELLOW)), run_time=1.0)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("foot x=3 beyond seg end x=2",
                 "灰色是延长线，垂足确实在线段外", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
