# -*- coding: utf-8 -*-
"""GrowFromPoint：起点 scale(0) 再线性插值到目标；point 可以是任意点。"""
from manim import *


class GrowPointOrigin(Scene):
    def construct(self):
        title = Text("从一个点长出来", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("GrowFromPoint · Transform", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        start1 = Dot(LEFT * 3 + DOWN * 0.4, radius=0.10, color=BLUE)
        sq1 = Square(side_length=1.3, color=TEAL).move_to(LEFT * 1.6 + UP * 0.6)
        self.add(start1, sq1)
        note = Text("起点在对象内部，point_color 只在开头可见", font="STLiti",
                    font_size=18, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(GrowFromPoint(sq1, start1.get_center(),
                                point_color=RED, run_time=2.6))
        self.wait(0.3)

        start2 = Dot(RIGHT * 1.2 + DOWN * 1.0, radius=0.10, color=BLUE)
        sq2 = Square(side_length=1.3, color=ORANGE).move_to(RIGHT * 3 + UP * 0.5)
        self.add(start2, sq2)
        note2 = Text("起点也可以在对象外部", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.play(GrowFromPoint(sq2, start2.get_center(), run_time=2.8))
        self.wait(0.4)
