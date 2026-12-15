# -*- coding: utf-8 -*-
"""三个基本图形的默认尺寸，以及 Triangle 的包围盒中心偏移。"""
import numpy as np

from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class DefaultSizes(Scene):
    def construct(self):
        title = cn("默认尺寸并不一致", 30).to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.4)

        y = 1.55
        c = Circle(color="#87c2a5", fill_opacity=0.85).move_to([-4.3, y, 0])
        s = Square(color="#525893", fill_opacity=0.85).move_to([0, y, 0])
        t = Triangle(color="#e07a5f", fill_opacity=0.85).move_to([4.3, y, 0])
        l0 = mono("r = 1.0", 22, "#87c2a5").move_to([-4.3, 0.15, 0])
        l1 = mono("2.0 x 2.0", 22, "#8FA3E0").move_to([0, 0.15, 0])
        l2 = mono("1.73 x 1.50", 22, "#e07a5f").move_to([4.3, 0.15, 0])
        self.play(FadeIn(c), FadeIn(s), FadeIn(t), run_time=0.8)
        self.play(FadeIn(l0), FadeIn(l1), FadeIn(l2), run_time=0.5)
        c0 = cap("Circle r=1 | Square side=2 | Triangle r=1",
                 "都是默认参数，圆和方一样大，三角形的框矮一截")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(1.8)
        self.play(FadeOut(c), FadeOut(s), FadeOut(t),
                  FadeOut(l0), FadeOut(l1), FadeOut(l2),
                  FadeOut(c0), run_time=0.6)

        tri = Triangle(color="#e07a5f", fill_opacity=0.3,
                       stroke_width=4).scale(2)
        tri.move_to([-3.4, -0.3, 0])
        self.play(Create(tri), run_time=0.9)
        ctr = tri.get_center()
        centroid = np.mean(tri.get_vertices(), axis=0)
        d1 = Dot(ctr, color=YELLOW, radius=0.07)
        g1 = Dot(centroid, color=TEAL, radius=0.07)
        t1 = mono("get_center (0, 0.5)", 18, YELLOW).next_to(
            d1, RIGHT, buff=0.14).shift(UP * 0.42)
        t2 = mono("centroid (0, 0)", 18, TEAL).next_to(
            g1, RIGHT, buff=0.14).shift(DOWN * 0.42)
        link = DashedLine(ctr, centroid, color=YELLOW, dash_length=0.07)
        self.play(FadeIn(d1), FadeIn(g1), Create(link), run_time=0.5)
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.4)
        c1 = cap("Triangle().get_center() = bbox center",
                 "默认差 0.25，放大 2 倍后偏移也翻倍", TEAL)
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.6)

        m1 = mono("Circle(radius=1)", 20).move_to([3.1, 1.0, 0])
        m2 = mono("Square(side_length=2)", 20).move_to([3.1, 0.45, 0])
        m3 = mono("Triangle(n=3, radius=1)", 20).move_to([3.1, -0.1, 0])
        n1 = cn("外接圆半径都是 1", 19, GRAY_B).move_to([3.1, -0.95, 0])
        n2 = cn("三角形只占 1.73 x 1.5", 19, GRAY_B).move_to([3.1, -1.4, 0])
        self.play(FadeIn(m1), FadeIn(m2), FadeIn(m3), run_time=0.5)
        self.play(FadeIn(n1), FadeIn(n2), run_time=0.4)
        self.wait(2.4)
