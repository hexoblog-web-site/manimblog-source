# -*- coding: utf-8 -*-
"""154-5 实证：展开参数 / 单个 Group 都能跑，传 list 直接报错。"""
from manim import *


class ArgsVsGroup(Scene):
    def column(self, x, head, color):
        dots = VGroup(*[
            VGroup(Dot(radius=0.25, color=c),
                   Text(n, font_size=19, color=WHITE)).arrange(DOWN, buff=0.12)
            for c, n in zip((BLUE, YELLOW, GREEN_B), ("a", "b", "c"))
        ]).arrange(RIGHT, buff=0.55).move_to([x, 0.55, 0])
        cap = Text(head, font_size=18, color=color)
        cap.move_to([x, -0.55, 0])
        return dots, cap

    def construct(self):
        title = Text("mobjects 是可变位置参数，不是列表",
                     font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.38)

        g1, c1 = self.column(-4.3, "CyclicReplace(*g)  ✓", GREEN_B)
        g2, c2 = self.column(0.0, "CyclicReplace(g)   ✓", GREEN_B)
        g3, c3 = self.column(4.3, "CyclicReplace([a,b,c])  ✗", RED)
        for pair in (g1, c1, g2, c2, g3, c3):
            self.add(pair)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(VGroup(g1, c1, g2, c2, g3, c3)), run_time=0.8)
        self.wait(0.4)

        self.play(CyclicReplace(*g1, path_arc=0),
                  CyclicReplace(g2, path_arc=0), run_time=1.8)
        cross = VGroup(
            Line([3.65, 2.10, 0], [4.95, 1.05, 0], color=RED, stroke_width=5),
            Line([4.95, 2.10, 0], [3.65, 1.05, 0], color=RED, stroke_width=5),
        )
        err = Text("TypeError", font_size=22, color=RED)
        err.move_to([4.3, -1.35, 0])
        self.play(Create(cross), FadeIn(err), run_time=0.7)

        note = Text("只有单个 Group / VGroup 会被自动展开",
                    font_size=21, color=GREY_A)
        note.move_to([0, -2.35, 0])
        detail = Text("传 list：Group 收到的是 list 本身，不是三个 Mobject",
                      font_size=18, color=GREY_B)
        detail.move_to([0, -2.95, 0])
        self.play(FadeIn(note), FadeIn(detail), run_time=0.7)
        self.wait(1.0)
