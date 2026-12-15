# -*- coding: utf-8 -*-
"""157-1 自动匹配：谁和谁配对，配对之后是平移还是变形。"""
from manim import *
from manim.animation.transform_matching_parts import (
    TransformMatchingShapes as TMS,
)


def tag(text, color=GREY_A, size=20):
    return Text(text, font_size=size, color=color)


class MatchBasics(Scene):
    def construct(self):
        title = Text("匹配看的是形状，不是名字", font_size=31, color=WHITE)
        title.to_edge(UP, buff=0.34)

        rows = [1.42, -0.02, -1.46]
        src = VGroup(
            RegularPolygon(n=8, color=YELLOW, radius=0.62),
            Star(color=GREEN, outer_radius=0.58),
            Circle(color=BLUE, radius=0.52),
        )
        tgt = VGroup(
            RegularPolygon(n=8, color=YELLOW, radius=0.62),
            Star(color=GREEN, outer_radius=0.58),
            Triangle(color=BLUE, radius=0.66),
        )
        for mob, y in zip(src, rows):
            mob.move_to([-3.9, y, 0])
        for mob, y in zip(tgt, rows):
            mob.move_to([3.9, y, 0])

        ghost = src.copy().set_opacity(0.22)
        lab_src = tag("之前", GREY_B, 18).move_to([-3.9, 2.42, 0])
        lab_tgt = tag("之后", GREY_B, 18).move_to([3.9, 2.42, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(
            LaggedStart(*[FadeIn(m, shift=RIGHT * 0.3) for m in src],
                        lag_ratio=0.15),
            FadeIn(lab_src),
            run_time=1.1,
        )
        self.wait(0.5)

        self.play(FadeIn(ghost), FadeIn(lab_tgt), run_time=0.5)
        self.play(TMS(src, tgt, transform_mismatches=True), run_time=2.2)
        self.wait(0.4)

        links = VGroup()
        for y in rows[:2]:
            links.add(DashedLine([-3.2, y, 0], [3.2, y, 0],
                                 color=TEAL_C, stroke_width=2,
                                 dash_length=0.12))
        v1 = tag("匹配 · 平移", TEAL_C, 17).move_to([5.70, rows[0], 0])
        v2 = tag("匹配 · 平移", TEAL_C, 17).move_to([5.70, rows[1], 0])
        v3 = tag("不匹配 · 变形", ORANGE, 17).move_to([5.70, rows[2], 0])
        links.add(v1)

        self.play(Create(links), FadeIn(v2), FadeIn(v3), run_time=1.1)
        self.wait(0.6)

        cap = Text("get_mobject_key：归一化后哈希点坐标", font_size=23,
                   color=GREY_A)
        cap.to_edge(DOWN, buff=0.34)
        self.play(FadeIn(cap, shift=UP * 0.15), run_time=0.5)
        self.wait(1.8)
