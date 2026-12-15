# -*- coding: utf-8 -*-
"""154-2 实证：Swap 是 CyclicReplace 的纯别名，且不限于两个对象。"""
from manim import *


class SwapIsAlias(Scene):
    def left_pair(self, x):
        return VGroup(*[
            VGroup(Circle().set_fill(BLUE, 0.3).set_stroke(BLUE, 4),
                   Text("A", font_size=24, color=WHITE)),
            VGroup(Square().set_fill(YELLOW, 0.3).set_stroke(YELLOW, 4),
                   Text("B", font_size=24, color=WHITE)),
        ]).arrange(RIGHT, buff=2.2).move_to([x, 0.85, 0])

    def construct(self):
        title = Text("Swap 是 CyclicReplace 的别名",
                     font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        left = self.left_pair(-3.7)
        right = self.left_pair(3.7)
        lcap = Text("Swap(A, B)", font_size=22, color=BLUE)
        lcap.move_to([-3.7, -0.35, 0])
        rcap = Text("CyclicReplace(A, B)", font_size=22, color=YELLOW)
        rcap.move_to([3.7, -0.35, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(left), FadeIn(right),
                  FadeIn(lcap), FadeIn(rcap), run_time=0.8)
        self.wait(0.4)
        self.play(Swap(*left), CyclicReplace(*right), run_time=2.2)
        self.wait(0.5)

        same = Text("同一个类、同一套参数、同一条弧线",
                    font_size=23, color=GREEN_B)
        same.move_to([0, -2.05, 0])
        self.play(FadeIn(same), run_time=0.6)

        # 第二幕：Swap 传三个对象
        self.play(FadeOut(left), FadeOut(right),
                  FadeOut(lcap), FadeOut(rcap), run_time=0.5)
        note = Text("Swap 没有数量检查：传 3 个照样循环",
                    font_size=22, color=ORANGE)
        note.move_to([0, 1.25, 0])
        three = VGroup(*[
            VGroup(Dot(radius=0.28, color=c),
                   Text(n, font_size=22, color=WHITE)).arrange(DOWN, buff=0.12)
            for c, n in zip((BLUE, YELLOW, GREEN_B), ("1", "2", "3"))
        ]).arrange(RIGHT, buff=2.4).move_to([0, -0.20, 0])
        self.play(FadeIn(note), run_time=0.5)
        self.play(FadeIn(three), run_time=0.7)
        self.play(Swap(*three, path_arc=0), run_time=2.0)

        end = Text("Swap(a, b, c) = CyclicReplace(a, b, c)",
                   font_size=22, color=GREEN_B)
        end.move_to([0, -2.85, 0])
        self.play(FadeIn(end), run_time=0.6)
        self.wait(0.9)
