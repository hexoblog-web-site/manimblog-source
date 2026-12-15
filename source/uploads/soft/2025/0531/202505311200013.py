# -*- coding: utf-8 -*-
"""多对象批量变换：逐对指定源与目标，多个动画同时播放。"""
from manim import *


class ManyAtOnce(Scene):
    def construct(self):
        title = Text("一次变换多个对象：逐对指定源与目标", font_size=30)
        title.to_edge(UP, buff=0.35)

        positions = [UP * 1.6, ORIGIN, DOWN * 1.6]
        circles = VGroup(*[
            Circle(radius=0.42, color=BLUE, stroke_width=6).move_to(
                3.0 * LEFT + p)
            for p in positions
        ])
        squares = VGroup(*[
            Square(side_length=0.82, color=YELLOW,
                   stroke_width=6).move_to(3.0 * RIGHT + p)
            for p in positions
        ])
        tag1 = Text("3 个圆 → 3 个方块（顺时针）",
                    font_size=20, color=GREY_B).move_to([0, 2.6, 0])
        self.add(tag1, circles, squares)
        self.play(*[
            ClockwiseTransform(c, s) for c, s in zip(circles, squares)
        ], run_time=2.6)

        tri_pos = [UP * 1.4, ORIGIN, DOWN * 1.4]
        tris = VGroup(*[
            Triangle(color=TEAL_B, stroke_width=6).scale(0.55).move_to(
                3.0 * LEFT + p)
            for p in tri_pos
        ])
        diamonds = VGroup(*[
            RegularPolygon(n=4, color=RED_B, stroke_width=6)
            .scale(0.52).move_to(3.0 * RIGHT + p)
            for p in tri_pos
        ])
        tag2 = Text("3 个三角 → 3 个菱形（逆时针）",
                    font_size=20, color=GREY_B).move_to([0, 2.6, 0])
        self.remove(tag1)
        self.play(FadeIn(tag2), FadeIn(tris), FadeIn(diamonds), run_time=0.5)
        self.play(*[
            CounterclockwiseTransform(t, d)
            for t, d in zip(tris, diamonds)
        ], run_time=2.6)
        note = Text("VGroup + zip：几对源目标就同时播几个变换",
                    font_size=18, color=YELLOW).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.8)
