# -*- coding: utf-8 -*-
"""move_to 给的是绝对坐标，和当前位置无关。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class MoveToAbsolute(Scene):
    def construct(self):
        title = cn("move_to 给的是绝对位置", 26).to_edge(UP, buff=0.3)
        pts = [LEFT * 4.2 + DOWN * 1.0, RIGHT * 3.4 + UP * 1.4,
               LEFT * 1.6 + UP * 2.0, RIGHT * 3.0 + DOWN * 1.6]
        marks = VGroup(*[Dot(p, radius=0.06, color=GREY_B) for p in pts])
        c = Circle(radius=0.55, color=YELLOW, fill_opacity=0.25)
        read = always_redraw(lambda: mono(
            "(%.1f, %.1f)" % (c.get_center()[0], c.get_center()[1]),
            26, YELLOW).to_corner(UR, buff=0.7))
        self.add(read)
        self.play(FadeIn(title), FadeIn(marks), Create(c), run_time=1.0)

        c1 = cap("move_to(LEFT * 4.2 + DOWN)", "第一个点，从原点一步跨过去")
        self.play(FadeIn(c1), run_time=0.4)
        self.play(c.animate.move_to(pts[0]), run_time=1.2)
        self.wait(0.7)

        c2 = cap("move_to(RIGHT * 3.4 + UP * 1.4)", "第二个点和起点无关，只认坐标")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        self.play(c.animate.move_to(pts[1]), run_time=1.3)
        self.wait(0.7)

        c3 = cap("move_to(p)", "每次都是「中心落到这个点」")
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        self.play(c.animate.move_to(pts[2]), run_time=1.2)
        self.play(c.animate.move_to(pts[3]), run_time=1.2)
        self.wait(1.0)
