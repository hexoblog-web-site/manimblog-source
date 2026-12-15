# -*- coding: utf-8 -*-
"""角度环只能用 AnnularSector：Annulus 没有 angle 参数，传了直接报错。"""
from manim import *

INK = "#1E293B"
SUB = "#475569"
BG = "#F5F8FD"
BLUE = "#2563EB"
ROSE = "#E11D48"
TEAL = "#0E9F9F"
VIOLET = "#7C3AED"


def cn(txt, size=18, color=INK):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=BLUE):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=BLUE):
    return VGroup(mono(code, 18, color), cn(text, 17, SUB)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.28)


class AnnularSectorAngle(Scene):
    def construct(self):
        self.camera.background_color = BG
        title = cn("带角度的环：只能换 AnnularSector", 28).to_edge(
            UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)

        bad = mono("Annulus(inner_radius=1, outer_radius=2, angle=PI/2)", 19,
                   ROSE).shift(UP * 1.4)
        err = mono("TypeError: got multiple values for keyword 'angle'", 17,
                   ROSE).next_to(bad, DOWN, buff=0.25)
        c0 = cap("arc.py: Annulus.__init__", "签名里只有内外径，angle 会被转交给父类")
        self.play(FadeIn(bad), run_time=0.5)
        self.play(FadeIn(err), FadeIn(c0), run_time=0.5)
        self.wait(2.0)
        self.play(FadeOut(bad), FadeOut(err), FadeOut(c0), run_time=0.4)

        sec = AnnularSector(inner_radius=0.9, outer_radius=1.9,
                            start_angle=0, angle=PI / 2, color=BLUE,
                            fill_opacity=1, stroke_width=0)
        c1 = cap("AnnularSector(angle=PI/2)",
                 "从 +x 轴起，逆时针扫 90 度，默认 angle 是 TAU/4")
        self.play(FadeIn(sec), run_time=0.9)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c1), run_time=0.3)

        sec2 = AnnularSector(inner_radius=0.9, outer_radius=1.9,
                             start_angle=PI / 2, angle=PI / 2, color=TEAL,
                             fill_opacity=1, stroke_width=0)
        c2 = cap("start_angle=PI/2", "起点转到正上方，角度大小不变，只是整体转了个身")
        self.play(Transform(sec, sec2), FadeIn(c2), run_time=1.4)
        self.wait(1.8)
        self.play(FadeOut(c2), run_time=0.3)

        neg = AnnularSector(inner_radius=0.9, outer_radius=1.9,
                            start_angle=0, angle=-PI / 2, color=VIOLET,
                            fill_opacity=1, stroke_width=0)
        c3 = cap("AnnularSector(angle=-PI/2)",
                 "负角度按顺时针扫，docstring 里写的 clockwise 就是这个意思",
                 VIOLET)
        self.play(FadeIn(neg), FadeIn(c3), run_time=1.2)
        self.wait(2.0)
