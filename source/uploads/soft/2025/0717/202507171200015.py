# -*- coding: utf-8 -*-
"""159-4 ReplacementTransform：场景里的对象真的被换掉了。"""
from manim import *


class ReplaceDemo(Scene):
    def construct(self):
        sq = Square(side_length=1.8, color=BLUE, stroke_width=7)
        sq.move_to([-3.3, -0.3, 0])
        ci = Circle(radius=1.05, color=GREEN, stroke_width=7)
        ci.move_to([2.7, -0.3, 0])

        self.add(sq)
        t1 = Text("起点只有方块", font_size=25, color=BLUE)
        t1.to_edge(UP, buff=0.5)
        self.play(FadeIn(t1), run_time=0.6)

        # 右上角一块“场景清单”面板
        head = Text("self.mobjects", font_size=20, color=GREY_B)
        head.move_to([3.4, 2.5, 0])
        row = Text("方块", font_size=24, color=BLUE)
        row.next_to(head, DOWN, buff=0.22)
        self.play(FadeIn(head), FadeIn(row), run_time=0.6)
        self.wait(0.9)

        t2 = Text("ReplacementTransform(方块, 圆)", font_size=24, color=GREY_A)
        t2.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(t2), run_time=0.5)
        self.play(ReplacementTransform(sq, ci), run_time=2.0)
        self.wait(0.8)

        new_row = Text("圆", font_size=24, color=GREEN)
        new_row.next_to(head, DOWN, buff=0.22)
        t1b = Text("方块已经离场", font_size=25, color=GREEN)
        t1b.to_edge(UP, buff=0.5)
        self.play(Transform(row, new_row), Transform(t1, t1b), run_time=0.6)

        note = Text("方块被移除，清单里只剩圆", font_size=24, color=GREEN)
        note.to_edge(DOWN, buff=0.55)
        self.play(Transform(t2, note), run_time=0.5)
        self.wait(1.8)
