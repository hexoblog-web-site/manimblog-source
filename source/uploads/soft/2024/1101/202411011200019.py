# -*- coding: utf-8 -*-
"""099-5 arrange 与 next_to 链不等价：前者整体居中，后者首位留原点。"""
from manim import *


class ArrangeVsNextTo(Scene):
    def construct(self):
        title = Text("arrange ≠ next_to 链：差在最后一步居中", font="STLiti",
                     font_size=28, color=WHITE).to_edge(UP, buff=0.42)

        # 上排：arrange
        arr = VGroup(*[
            Square(side_length=0.6, color=TEAL).set_fill(TEAL, opacity=0.5)
            for _ in range(3)
        ]).arrange(RIGHT, buff=0.3).shift(UP * 1.2)
        lab1 = Text("VGroup(...).arrange(RIGHT, 0.3)", font="Consolas",
                    font_size=16, color=TEAL).next_to(arr, UP, buff=0.25)

        # 下排：next_to 链，首位留原点
        s = [Square(side_length=0.6, color=ORANGE).set_fill(ORANGE, opacity=0.5)
             for _ in range(3)]
        s[1].next_to(s[0], RIGHT, buff=0.3)
        s[2].next_to(s[1], RIGHT, buff=0.3)
        chain = VGroup(*s).shift(DOWN * 1.2)
        lab2 = Text("s1.next_to(s0); s2.next_to(s1)", font="Consolas",
                    font_size=16, color=ORANGE).next_to(chain, DOWN, buff=0.25)

        # 原点准星
        cross = VGroup(
            Line(ORIGIN + DOWN * 0.15, ORIGIN + UP * 0.15, color=RED),
            Line(ORIGIN + LEFT * 0.15, ORIGIN + RIGHT * 0.15, color=RED),
        )

        note = Text("两者相对间距相同，但 arrange 多做一次 self.center()",
                    font="STLiti", font_size=18, color=GREY_A
                    ).to_edge(DOWN, buff=0.4)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(arr), FadeIn(lab1), run_time=0.7)
        self.play(FadeIn(chain), FadeIn(lab2), run_time=0.7)
        self.play(FadeIn(cross), FadeIn(note), run_time=0.5)
        self.wait(1.3)
