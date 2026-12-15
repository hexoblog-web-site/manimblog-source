# -*- coding: utf-8 -*-
"""改顶点：set_points_as_corners 末尾不重复首点，多边形就合不上。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ReshapePoints(Scene):
    def construct(self):
        title = cn("建好之后，还能整批换点", 26).to_edge(UP, buff=0.24)
        self.play(FadeIn(title), run_time=0.5)

        sq = Polygon([-1.2, -1.2, 0], [1.2, -1.2, 0], [1.2, 1.2, 0],
                     [-1.2, 1.2, 0], color=GREY_B, fill_opacity=0.15)
        sq.shift(UP * 0.35)
        c0 = cap("poly.set_points_as_corners(pts)", "顶点坐标可以整批重设，不用重新 new")
        self.play(FadeIn(c0), run_time=0.4)
        self.play(Create(sq), run_time=1.1)
        self.wait(1.0)
        self.play(FadeOut(sq), run_time=0.5)

        pts = [[-1.5, -1.1, 0], [1.5, -1.1, 0], [0.2, 1.25, 0]]
        openp = Polygon([-1.2, -1.2, 0], [1.2, -1.2, 0], [1.2, 1.2, 0],
                        [-1.2, 1.2, 0], color=RED)
        openp.set_points_as_corners(pts)
        openp.shift(LEFT * 3.2 + UP * 0.5)
        t1 = cn("只给三个点", 19, RED).next_to(openp, DOWN, buff=0.34)

        closep = Polygon([-1.2, -1.2, 0], [1.2, -1.2, 0], [1.2, 1.2, 0],
                         [-1.2, 1.2, 0], color=GREEN, fill_opacity=0.2)
        closep.set_points_as_corners(pts + [pts[0]])
        closep.shift(RIGHT * 3.2 + UP * 0.5)
        t2 = cn("末尾补回首点", 19, GREEN).next_to(closep, DOWN, buff=0.34)

        c1 = cap("set_points_as_corners(pts)", "只连出两段线，最后一侧是缺口",
                 RED_C)
        self.play(ReplacementTransform(c0, c1), run_time=0.4)
        self.play(Create(openp), FadeIn(t1), run_time=1.3)
        self.wait(1.4)

        c2 = cap("set_points_as_corners(pts + [pts[0]])",
                 "多写一次首点，三段线首尾相接才闭合", GREEN_C)
        self.play(ReplacementTransform(c1, c2), run_time=0.4)
        self.play(Create(closep), FadeIn(t2), run_time=1.3)
        self.wait(1.8)
