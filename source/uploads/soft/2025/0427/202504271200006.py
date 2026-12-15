# -*- coding: utf-8 -*-
"""shift：淡入起点反向偏移 shifted 向量，终点仍在原位。"""
from manim import *


class FadeShiftDemo(Scene):
    def construct(self):
        title = Text("shift：淡入时顺带平移", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("FadeIn(shift=...) · FadeOut(shift=...)", font="Consolas",
                   font_size=16, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        shapes = VGroup(
            Square(side_length=1.0, color=BLUE).shift(LEFT * 3.6),
            Circle(radius=0.5, color=TEAL).shift(LEFT * 1.2),
            Triangle(color=RED).shift(RIGHT * 1.2),
            Star(color=YELLOW).shift(RIGHT * 3.6),
        )
        labels = VGroup(
            Text("默认", font="STLiti", font_size=16, color=BLUE
                 ).next_to(shapes[0], DOWN, buff=0.25),
            Text("shift=UP*2", font="Consolas", font_size=14, color=TEAL
                 ).next_to(shapes[1], DOWN, buff=0.25),
            Text("shift=RIGHT", font="Consolas", font_size=14, color=RED
                 ).next_to(shapes[2], DOWN, buff=0.25),
            Text("shift=DOWN*2", font="Consolas", font_size=14, color=YELLOW
                 ).next_to(shapes[3], DOWN, buff=0.25),
        )
        self.add(labels)

        note = Text("四个形状从各自方向淡入到终点", font="STLiti",
                    font_size=18, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        anims = [
            FadeIn(shapes[0], run_time=2.4),
            FadeIn(shapes[1], shift=UP * 2, run_time=2.4),
            FadeIn(shapes[2], shift=RIGHT, run_time=2.4),
            FadeIn(shapes[3], shift=DOWN * 2, run_time=2.4),
        ]
        self.play(AnimationGroup(*anims, lag_ratio=0.15))
        self.wait(0.4)
