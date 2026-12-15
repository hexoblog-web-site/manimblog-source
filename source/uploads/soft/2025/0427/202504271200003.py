# -*- coding: utf-8 -*-
"""FadeIn/FadeOut 默认用法：只改透明度，位置尺寸不变。"""
from manim import *


class FadeBasic(Scene):
    def construct(self):
        title = Text("淡入淡出：只改透明度", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("FadeIn · FadeOut", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        square = Square(side_length=1.6, color=BLUE).shift(LEFT * 2.4)
        circle = Circle(radius=0.8, color=RED).shift(RIGHT * 2.4)
        self.add(circle)

        note = Text("FadeIn：从全透明变成原样", font="STLiti",
                    font_size=18, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(FadeIn(square, run_time=2.2))
        self.wait(0.3)

        note2 = Text("FadeOut：从原样淡到全透明并移除", font="STLiti",
                     font_size=18, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.play(FadeOut(circle, run_time=2.2))
        self.wait(0.4)
