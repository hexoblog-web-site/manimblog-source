# -*- coding: utf-8 -*-
"""SpinInFromNothing：spiral_path(angle) 让点走螺旋，angle 默认 PI/2。"""
from manim import *


class SpinInAngles(Scene):
    def construct(self):
        title = Text("边转边长出来", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("SpinInFromNothing · spiral_path(angle)", font="Consolas",
                   font_size=17, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        shapes = VGroup(*[
            Square(side_length=1.2, color=c).move_to(p)
            for c, p in zip([BLUE, RED, GREEN],
                            [LEFT * 3.6, ORIGIN, RIGHT * 3.6])
        ])
        self.add(shapes)
        labels = VGroup(
            Text("默认", font="STLiti", font_size=17, color=BLUE
                 ).next_to(shapes[0], DOWN, buff=0.3),
            Text("半圈", font="STLiti", font_size=17, color=RED
                 ).next_to(shapes[1], DOWN, buff=0.3),
            Text("整圈", font="STLiti", font_size=17, color=GREEN
                 ).next_to(shapes[2], DOWN, buff=0.3),
        )
        angles = VGroup(
            Text("PI/2", font="Consolas", font_size=15, color=BLUE
                 ).next_to(labels[0], DOWN, buff=0.08),
            Text("PI", font="Consolas", font_size=15, color=RED
                 ).next_to(labels[1], DOWN, buff=0.08),
            Text("2*PI", font="Consolas", font_size=15, color=GREEN
                 ).next_to(labels[2], DOWN, buff=0.08),
        )
        self.add(angles)
        self.add(labels)

        note = Text("angle 决定长到完整大小前转过多少", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(SpinInFromNothing(shapes[0], run_time=3.0),
                  SpinInFromNothing(shapes[1], angle=PI, run_time=3.0),
                  SpinInFromNothing(shapes[2], angle=2 * PI, run_time=3.0))
        self.wait(0.5)
