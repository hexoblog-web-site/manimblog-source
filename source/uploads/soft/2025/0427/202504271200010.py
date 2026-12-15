# -*- coding: utf-8 -*-
"""target_position：传坐标或 Mobject，按目标中心算出 shift。"""
from manim import *


class FadeTargetDemo(Scene):
    def construct(self):
        title = Text("target_position：从指定点淡入", font="STLiti",
                     font_size=29).to_edge(UP, buff=0.35)
        sub = Text("FadeIn(target_position=dot)", font="Consolas",
                   font_size=16, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        dot = Dot(LEFT * 4 + UP * 1.4, radius=0.12, color=YELLOW)
        word = Text("目标", font="STLiti", font_size=40, color=BLUE).shift(RIGHT * 1.5)
        self.add(dot, word)

        note = Text("黄色小点就是起始位置", font="STLiti",
                    font_size=18, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(FadeIn(word, target_position=dot, run_time=2.8))
        self.wait(0.3)

        note2 = Text("FadeOut：朝目标点淡出", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.play(FadeOut(word, target_position=dot, run_time=2.6))
        self.wait(0.4)
