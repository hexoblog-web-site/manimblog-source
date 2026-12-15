# -*- coding: utf-8 -*-
"""move_to 移动的是包围盒中心：组合居中后，三角形并不在原点。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def box(g, color=YELLOW):
    r = Rectangle(width=g.width + 0.22, height=g.height + 0.22,
                  color=color, stroke_width=2).move_to(g.get_center())
    return DashedVMobject(r, num_dashes=46)


def cross(p, color=YELLOW):
    return VGroup(Line(p + LEFT * 0.3, p + RIGHT * 0.3, color=color,
                       stroke_width=3),
                  Line(p + DOWN * 0.3, p + UP * 0.3, color=color,
                       stroke_width=3))


class GroupCentering(Scene):
    def construct(self):
        title = VGroup(mono("move_to", 30, WHITE),
                       cn(" 移的是包围盒中心", 30)).arrange(RIGHT, buff=0.2)
        title.to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.4)

        m = MathTex(r"\mathbb{M}", fill_color=WHITE).scale(7)
        m.shift(2.25 * LEFT + 1.5 * UP)
        circle = Circle(color="#87c2a5", fill_opacity=1).shift(LEFT)
        square = Square(color="#525893", fill_opacity=1).shift(UP)
        tri = Triangle(color="#e07a5f", fill_opacity=1).shift(RIGHT)
        logo = VGroup(tri, square, circle, m).scale(0.72)
        logo.move_to([-3.5, -0.15, 0])
        self.play(FadeIn(logo), run_time=1.0)

        b0 = box(logo)
        p0 = logo.get_center()
        d0 = Dot(p0, color=YELLOW, radius=0.07)
        l0 = mono("bbox center", 18, YELLOW).next_to(b0, UP, buff=0.14)
        self.play(Create(b0), FadeIn(d0), run_time=0.7)
        self.play(FadeIn(l0), run_time=0.3)
        c0 = cap("logo.get_center()", "组合的中心是虚线框的中心，不是某个图形")
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(1.8)

        self.play(FadeOut(b0), FadeOut(d0), FadeOut(l0),
                  FadeOut(c0), run_time=0.4)
        self.play(logo.animate.move_to(ORIGIN), run_time=1.2)
        b1 = box(logo, TEAL)
        org = cross(ORIGIN, YELLOW)
        d1 = Dot(ORIGIN, color=YELLOW, radius=0.07)
        c1 = cap("logo.move_to(ORIGIN)", "把包围盒中心搬到原点，四个图形整体平移", TEAL)
        self.play(Create(b1), FadeIn(org), FadeIn(d1), run_time=0.7)
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.8)

        pc = tri.get_center()
        d2 = Dot(pc, color=WHITE, radius=0.09)
        l2 = mono("(%.2f, %.2f)" % (pc[0], pc[1]), 20, ORANGE)
        l2.move_to([pc[0], b1.get_bottom()[1] - 0.45, 0])
        conn = DashedLine(pc, l2.get_top(), color=ORANGE, dash_length=0.06)
        self.play(FadeIn(d2), Create(conn), run_time=0.5)
        self.play(FadeIn(l2), run_time=0.3)
        c2 = cap("tri.get_center() != ORIGIN", "M 太宽把包围盒带偏，三角形落在右下", ORANGE)
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.4)
        self.wait(2.6)
