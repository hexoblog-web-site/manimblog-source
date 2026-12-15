# -*- coding: utf-8 -*-
"""scale：淡入缩放起点副本、淡出缩放终点副本，对象本体尺寸不变。"""
from manim import *


class FadeScaleDemo(Scene):
    def construct(self):
        title = Text("scale：淡入淡出时带缩放", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("FadeIn/FadeOut(scale=...)", font="Consolas",
                   font_size=16, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        shapes = VGroup(
            Square(side_length=1.1, color=BLUE).shift(LEFT * 3.6 + UP * 0.9),
            Square(side_length=1.1, color=RED).shift(LEFT * 1.2 + UP * 0.9),
            Square(side_length=1.1, color=TEAL).shift(RIGHT * 1.2 + UP * 0.9),
            Square(side_length=1.1, color=YELLOW).shift(RIGHT * 3.6 + UP * 0.9),
        )
        labels = VGroup(
            Text("默认 1", font="STLiti", font_size=16, color=BLUE
                 ).next_to(shapes[0], DOWN, buff=0.25),
            Text("scale=0.5", font="Consolas", font_size=15, color=RED
                 ).next_to(shapes[1], DOWN, buff=0.25),
            Text("scale=1.5", font="Consolas", font_size=15, color=TEAL
                 ).next_to(shapes[2], DOWN, buff=0.25),
            Text("scale=2", font="Consolas", font_size=15, color=YELLOW
                 ).next_to(shapes[3], DOWN, buff=0.25),
        )
        self.add(labels)

        note = Text("淡入起点副本的缩放倍数", font="STLiti",
                    font_size=18, color=YELLOW).to_edge(DOWN, buff=0.75)
        self.play(FadeIn(note), run_time=0.3)
        self.play(FadeIn(shapes[0], run_time=2.2),
                  FadeIn(shapes[1], scale=0.5, run_time=2.2),
                  FadeIn(shapes[2], scale=1.5, run_time=2.2),
                  FadeIn(shapes[3], scale=2, run_time=2.2))
        self.wait(0.4)
