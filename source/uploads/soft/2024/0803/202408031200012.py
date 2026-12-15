# -*- coding: utf-8 -*-
"""支2：弯折路径——按弧长比例取点，不是按顶点序号等分。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ArcLengthProportion(Scene):
    def construct(self):
        title = cn("弯折路径：按弧长取点，不是按顶点", 26).to_edge(
            UP, buff=0.26)
        # 三段长度不等的折线：2、4、2（总长 8）
        p0, p1, p2, p3 = LEFT * 4, LEFT * 2, RIGHT * 2, RIGHT * 4
        poly = VMobject(color=BLUE_C)
        poly.set_points_as_corners([p0, p1, p2, p3])
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(poly), run_time=1.4)

        vdots = VGroup(*[Dot(p, color=TEAL_C) for p in (p0, p1, p2, p3)])
        labels = VGroup(*[
            mono(s, 14, TEAL_C).next_to(p, DOWN, buff=0.18)
            for s, p in zip(("0", "2", "6", "8"), (p0, p1, p2, p3))
        ])
        self.play(FadeIn(vdots), FadeIn(labels), run_time=0.6)
        c0 = cap("段长 2 + 4 + 2 = 8",
                 "顶点在 0 / 2 / 6 / 8，不是等距的", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)

        # alpha=0.5 落在第2段中点（弧长 4 处），而不是第2个顶点
        target = poly.point_from_proportion(0.5)
        self.play(FadeIn(Dot(target, color=YELLOW_C, radius=0.09)),
                  run_time=0.5)
        guide = DashedLine(target + UP * 1.2, target + DOWN * 0.6,
                           color=YELLOW_C, stroke_opacity=0.5)
        self.play(Create(guide), run_time=0.6)
        c1 = cap("point_from_proportion(0.5)",
                 "落在弧长 4 处（第2段中点），非第二个顶点", YELLOW_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
