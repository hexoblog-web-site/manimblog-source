# -*- coding: utf-8 -*-
"""019-S3：stroke_width 在 .scale() 下的表现——数值不变，视觉相对变细。0.22.1 实测。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


def cn(txt, size=17, color=WHITE):
    return Text(txt, font=CN, font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font=MONO, font_size=size, color=color)


def cap(cn_txt, en_txt, color=YELLOW, size=15):
    return VGroup(mono(en_txt, size, color), cn(cn_txt, size, color)).arrange(
        RIGHT, buff=0.12)


class StrokeWidthScale(Scene):
    """.scale() 只缩放几何点，不改变 stroke_width 数值（实测 8 -> 8）。"""

    def construct(self):
        title = VGroup(
            cn("描边与缩放：", 28, BLUE_B),
            mono("stroke_width / .scale()", 22, BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        base = Circle(radius=1.0, stroke_color=GOLD, stroke_width=8)
        small = base.copy().scale(0.5).move_to(LEFT * 4.3 + UP * 0.65)
        normal = base.copy().move_to(UP * 0.65)
        big = base.copy().scale(2).move_to(RIGHT * 4.3 + UP * 0.65)
        self.play(*[FadeIn(o) for o in (small, normal, big)], run_time=1.0)

        labels = VGroup(
            VGroup(
                mono("scale(0.5)", 15, GREY_B),
                mono("sw=8.000", 13, GREY_B),
            ).arrange(DOWN, buff=0.08).next_to(small, DOWN, buff=0.28),
            VGroup(
                mono("scale(1)", 15, GREY_B),
                mono("sw=8.000", 13, GREY_B),
            ).arrange(DOWN, buff=0.08).next_to(normal, DOWN, buff=0.28),
            VGroup(
                mono("scale(2)", 15, GREY_B),
                mono("sw=8.000", 13, GREY_B),
            ).arrange(DOWN, buff=0.08).next_to(big, DOWN, buff=0.28),
        )
        self.play(FadeIn(labels), run_time=0.5)

        proof = VGroup(
            VGroup(
                cn("半径 ", 15, GOLD),
                mono("0.5 / 1 / 2", 15, GOLD),
                cn("，", 15, GOLD),
                mono("stroke_width", 15, GOLD),
                cn(" 都是 ", 15, GOLD),
                mono("8.000", 15, GOLD),
            ).arrange(RIGHT, buff=0.05),
            VGroup(
                cn("实测：", 15, GOLD),
                mono(".scale()", 15, GOLD),
                cn(" 不动描边宽度，放大后线相对变细", 15, GOLD),
            ).arrange(RIGHT, buff=0.05),
        ).arrange(DOWN, buff=0.12).move_to(DOWN * 1.85)
        self.play(FadeIn(proof), run_time=0.6)

        hint = VGroup(
            cn("想让描边一起变粗，要显式 ", 14, YELLOW),
            mono("set_stroke(width=...)", 14, YELLOW),
            cn("，别指望 ", 14, YELLOW),
            mono(".scale()", 14, YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.8)
        self.play(FadeIn(hint), run_time=0.5)
        self.wait(1.6)
