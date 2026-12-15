# -*- coding: utf-8 -*-
"""Wiggle：每帧复位到起点，再按 wiggle(alpha) 缩放并旋转。"""
from manim import *


class WiggleDemo(Scene):
    def construct(self):
        title = Text("抖动强调：原地晃几下就停下", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("Wiggle · Animation", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN, buff=0.12)
        text = Text("WIGGLE", font="Consolas", font_size=46, color=BLUE
                    ).move_to(UP * 1.2)
        rect = Rectangle(width=2.2, height=0.9, color=BLUE).shift(DOWN * 1.3)
        self.add(title, sub, text, rect)

        note = Text("默认：缩放 1.1、角度 0.01×2π、晃 6 次", font="STLiti",
                    font_size=18, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(Wiggle(text, run_time=2.6), Wiggle(rect, run_time=2.6))
        self.wait(0.3)

        note2 = Text("scale_value=1.4：鼓得更大", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.play(Wiggle(text, scale_value=1.4, run_time=2.6),
                  Wiggle(rect, scale_value=1.4, run_time=2.6))
        self.wait(0.3)

        note3 = Text("转角 π/4、n_wiggles=4：摆幅大、次数少", font="STLiti",
                     font_size=18, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note2), run_time=0.2)
        self.play(FadeIn(note3), run_time=0.25)
        self.play(Wiggle(text, rotation_angle=PI / 4, n_wiggles=4,
                         run_time=2.8),
                  Wiggle(rect, rotation_angle=PI / 4, n_wiggles=4,
                         run_time=2.8))
        self.wait(0.4)
