# -*- coding: utf-8 -*-
"""Difference 也能拼环，但 Create 在 fill-only 的环上会把洞画残。"""
from manim import *

INK = "#1E293B"
SUB = "#475569"
BG = "#F5F8FD"
BLUE = "#2563EB"
ROSE = "#E11D48"
TEAL = "#0E9F9F"
ORANGE = "#F97316"


def cn(txt, size=18, color=INK):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=BLUE):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=BLUE):
    return VGroup(mono(code, 18, color), cn(text, 17, SUB)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.28)


class DifferenceRing(Scene):
    def construct(self):
        self.camera.background_color = BG
        title = cn("另一条路：两个圆做差，也能得到环", 28).to_edge(
            UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)

        diff = Difference(Circle(radius=1.8), Circle(radius=0.9), color=BLUE,
                          fill_opacity=1).shift(LEFT * 3.3 + UP * 0.4)
        diff.set_stroke(width=0)
        ann = Annulus(inner_radius=0.9, outer_radius=1.8, color=ROSE,
                      fill_opacity=1, stroke_width=0).shift(
                          RIGHT * 3.3 + UP * 0.4)
        t1 = mono("Difference", 16, BLUE).next_to(diff, DOWN, buff=0.3)
        t2 = mono("Annulus", 16, ROSE).next_to(ann, DOWN, buff=0.3)
        self.play(FadeIn(diff), FadeIn(t1), run_time=0.9)
        self.play(FadeIn(ann), FadeIn(t2), run_time=0.9)
        c0 = cap("Difference(Circle(1.8), Circle(0.9))",
                 "布尔运算拼出来的环，和 Annulus 外廓完全重合")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("16 curves vs 18 curves",
                 "Annulus 只拼两圈点，Difference 还要算交点，段数更多", TEAL)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
        self.play(*[FadeOut(m) for m in (c1, diff, ann, t1, t2)], run_time=0.5)

        # Create 的坑：单条路径先走外圈，再倒着走内圈
        ring = Annulus(inner_radius=0.9, outer_radius=1.8, color=BLUE,
                       fill_opacity=1, stroke_width=0)
        c2 = cap("Create(ring)", "沿着一条 64 点路径走：先外圈，再倒着走内圈")
        self.play(FadeIn(c2), run_time=0.4)
        self.play(Create(ring), run_time=4.0)
        c3 = cap("mid-way: solid patch + half hole",
                 "先走外圈、再倒着补内圈，中途是实心块和半截的洞", ORANGE)
        self.play(FadeIn(c3), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c3), FadeOut(ring), run_time=0.5)

        c4 = cap("FadeIn(ring)", "只想让它出现，用 FadeIn 或 GrowFromCenter 更稳")
        ring2 = Annulus(inner_radius=0.9, outer_radius=1.8, color=BLUE,
                        fill_opacity=1, stroke_width=0)
        self.play(FadeIn(ring2), FadeIn(c4), run_time=1.0)
        self.wait(1.8)
