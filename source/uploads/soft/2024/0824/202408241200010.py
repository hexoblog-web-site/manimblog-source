# -*- coding: utf-8 -*-
"""Annulus 两个半径：内径管洞、外径管外廓，中间那块是真空洞。"""
from manim import *

INK = "#1E293B"
SUB = "#475569"
BG = "#F5F8FD"
BLUE = "#2563EB"
TEAL = "#0E9F9F"
ORANGE = "#F97316"
MUTED = "#94A3B8"


def cn(txt, size=18, color=INK):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=BLUE):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=BLUE):
    return VGroup(mono(code, 18, color), cn(text, 17, SUB)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.28)


def tag(txt, color=SUB, size=15):
    return Text(txt, font="Consolas", font_size=size, color=color)


class AnnulusRadii(Scene):
    def construct(self):
        self.camera.background_color = BG
        title = cn("Annulus：两个半径直接给出一个环", 28).to_edge(
            UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)

        specs = [(0.4, 0.9, BLUE), (0.9, 1.9, TEAL), (1.6, 1.9, ORANGE)]
        xs = [-4.1, 0.0, 4.1]
        rings = VGroup()
        for (i0, o0, col), x in zip(specs, xs):
            r = Annulus(inner_radius=i0, outer_radius=o0, color=col,
                        fill_opacity=1, stroke_width=0).shift(
                            RIGHT * x + UP * 0.55)
            rings.add(r)
        labels = VGroup(*[
            tag("(%s, %s)" % (i0, o0), SUB, 16).next_to(r, DOWN, buff=0.3)
            for (i0, o0, _), r in zip(specs, rings)])
        self.play(LaggedStart(*[FadeIn(r) for r in rings], lag_ratio=0.22),
                  run_time=1.6)
        self.play(FadeIn(labels), run_time=0.5)

        c0 = cap("Annulus(inner_radius=1, outer_radius=2)",
                 "默认 fill_opacity=1、stroke_width=0，画出来是实心环")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), FadeOut(labels), run_time=0.4)

        # 中间那个环是空洞：放一个小点证明中心什么都没有
        probe = rings[1]
        dot = Dot(probe.get_center(), radius=0.06, color=MUTED)
        ring_in = Circle(radius=0.9, color=MUTED, stroke_width=1.5,
                         stroke_opacity=0.9).move_to(probe.get_center())
        c1 = cap("hole = inner_radius",
                 "外圈点逆时针、内圈点顺时针，两条子路径绕出中间的空洞")
        self.play(FadeIn(dot), Create(ring_in), run_time=1.0)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c1), FadeOut(dot), run_time=0.3)
        self.play(FadeOut(ring_in), FadeOut(rings[0]), FadeOut(rings[2]),
                  run_time=0.4)

        # 只改内径：外廓不动，环变粗
        thick = Annulus(inner_radius=0.25, outer_radius=1.9, color=TEAL,
                        fill_opacity=1, stroke_width=0).move_to(
                            probe.get_center())
        c2 = cap("inner_radius 0.9 -> 0.25",
                 "外径没动，外廓就不动；洞小了，环自然变粗", TEAL)
        self.play(Transform(probe, thick), FadeIn(c2), run_time=1.6)
        self.wait(1.8)
