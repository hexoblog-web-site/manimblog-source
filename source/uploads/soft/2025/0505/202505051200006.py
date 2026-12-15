# -*- coding: utf-8 -*-
"""Circumscribe：临时沿对象轮廓画一圈框，画完就撤掉。"""
from manim import *


class CircumscribeDemo(Scene):
    def construct(self):
        title = Text("外接描边：把注意力圈起来", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("Circumscribe · Succession", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN, buff=0.12)
        rect = Rectangle(width=3.2, height=1.8, color=BLUE)
        self.add(title, sub, rect)

        note = Text("默认：矩形闪光框，time_width=0.3", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(Circumscribe(rect, run_time=2.2))
        self.wait(0.3)

        note2 = Text("换成圆形：shape=Circle", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.play(Circumscribe(rect, shape=Circle, color=TEAL,
                               run_time=2.2))
        self.wait(0.3)

        note3 = Text("淡入再擦除：fade_in=True", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note2), run_time=0.2)
        self.play(FadeIn(note3), run_time=0.25)
        self.play(Circumscribe(rect, fade_in=True, buff=0.25,
                               color=RED, run_time=2.4))
        self.wait(0.3)

        note4 = Text("画出再淡出：fade_out=True", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note3), run_time=0.2)
        self.play(FadeIn(note4), run_time=0.25)
        self.play(Circumscribe(rect, fade_out=True, buff=0.25,
                               color=GREEN, run_time=2.4))
        self.wait(0.4)
