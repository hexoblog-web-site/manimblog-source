# -*- coding: utf-8 -*-
import math
"""107-5 buff 与方向的组合：标签离角的距离与方向。"""
from manim import *


class BuffAndDirection(Scene):
    def construct(self):
        title = Text("next_to 的 buff 与方向组合", font="STLiti",
                     font_size=31, color=WHITE).to_edge(UP, buff=0.42)

        specs = [
            ("buff=0.05", 0.05, DOWN + LEFT),
            ("buff=0.30", 0.30, DOWN + LEFT),
            ("buff=0.30", 0.30, LEFT),
            ("buff=0.30", 0.30, DOWN),
        ]
        rects = VGroup(*[
            Rectangle(width=3.6, height=1.25, color=BLUE)
            for _ in specs
        ]).arrange(DOWN, buff=0.28).shift(DOWN * 0.35)

        groups = VGroup()
        for rect, (code, buff, direction) in zip(rects, specs):
            lab = MathTex("A", color=YELLOW).next_to(
                rect.get_corner(DOWN + LEFT), direction, buff=buff)
            cap = Text(code + "  dir=" +
                       ("DL" if np.array_equal(direction, DOWN + LEFT) else
                        "L" if np.array_equal(direction, LEFT) else "D"),
                       font="Consolas", font_size=14, color=GREY_B
                       ).next_to(rect, RIGHT, buff=0.3)
            groups.add(VGroup(rect, lab, cap))

        self.play(FadeIn(title), run_time=0.5)
        for g in groups:
            self.play(Create(g[0]), FadeIn(g[1], g[2]), run_time=0.7)
        self.wait(1.4)
