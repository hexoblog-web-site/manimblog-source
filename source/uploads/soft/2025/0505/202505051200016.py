# -*- coding: utf-8 -*-
"""Indicate：短暂放大并改色，默认 rate_func=there_and_back。"""
from manim import *


class IndicateDemo(Scene):
    def construct(self):
        title = Text("短暂强调：放大再回到原样", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("Indicate · Transform", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN, buff=0.12)
        text = Text("IMPORTANT", font="Consolas", font_size=44, color=BLUE
                    ).move_to(UP * 1.4)
        circle = Circle(radius=0.8, color=BLUE).shift(DOWN * 1.2)
        self.add(title, sub, text, circle)

        note = Text("默认：放大 1.2 倍并变黄，随后复原", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(Indicate(text, run_time=2.4),
                  Indicate(circle, run_time=2.4))
        self.wait(0.3)

        note2 = Text("scale_factor=1.5：放大幅度加大", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.play(Indicate(text, scale_factor=1.5, run_time=2.4),
                  Indicate(circle, scale_factor=1.5, run_time=2.4))
        self.wait(0.3)

        note3 = Text("color=GREEN：换成绿色高亮", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note2), run_time=0.2)
        self.play(FadeIn(note3), run_time=0.25)
        self.play(Indicate(text, color=GREEN, run_time=2.4),
                  Indicate(circle, color=GREEN, run_time=2.4))
        self.wait(0.3)

        note4 = Text("换速率：去而复返带停顿", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note3), run_time=0.2)
        self.play(FadeIn(note4), run_time=0.25)
        self.play(Indicate(text, rate_func=there_and_back_with_pause,
                           run_time=2.8),
                  Indicate(circle, rate_func=there_and_back_with_pause,
                           run_time=2.8))
        self.wait(0.4)
