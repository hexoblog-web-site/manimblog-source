# -*- coding: utf-8 -*-
"""159-1 Transform：原对象就地变形，目标从不进场景。"""
from manim import *


class ArcTransformDemo(Scene):
    def construct(self):
        sq = Square(side_length=2, color=BLUE, stroke_width=7)
        sq.move_to([-3.3, -1.3, 0])
        ci = Circle(radius=1.15, color=RED, stroke_width=7)
        ci.move_to([3.3, 1.3, 0])
        # 只把起点加进场景，目标对象自始至终没 add
        self.add(sq)
        sq.save_state()

        t1 = Text("起点：方块在场景里", font_size=24, color=BLUE)
        t1.to_edge(UP, buff=0.45)
        self.play(FadeIn(t1), run_time=0.6)
        self.wait(0.8)

        tip = Text("Transform(方块, 圆)：方块自己变形，圆不进场",
                   font_size=24, color=GREY_A)
        tip.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(tip), run_time=0.5)
        self.play(Transform(sq, ci), run_time=1.9)
        t1b = Text("方块还在场景里，只是长成了圆", font_size=24, color=GREY_A)
        t1b.to_edge(UP, buff=0.45)
        self.play(Transform(t1, t1b), run_time=0.5)
        self.wait(1.1)

        # 回退到方块，换成走圆弧
        t2 = Text("Restore 回去，这次走圆弧", font_size=24, color=YELLOW)
        t2.to_edge(DOWN, buff=0.5)
        self.play(Transform(tip, t2), run_time=0.5)
        self.play(Restore(sq), run_time=1.0)
        self.wait(0.5)

        t3 = Text("path_arc=PI：点沿半圆运动", font_size=24, color=YELLOW)
        t3.to_edge(DOWN, buff=0.5)
        self.play(Transform(tip, t3), run_time=0.4)
        self.play(Transform(sq, ci, path_arc=PI), run_time=2.2)
        self.wait(1.2)
