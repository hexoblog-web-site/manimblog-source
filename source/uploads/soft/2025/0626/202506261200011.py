# -*- coding: utf-8 -*-
"""154-3 实证：path_arc 的 0 / 正 / 负三档，以及对象不自转。"""
from manim import *


class ArcPath(Scene):
    def row(self, y, label, color):
        left = VGroup(
            Rectangle(width=1.5, height=0.9, color=BLUE,
                      stroke_width=4, fill_color=BLUE, fill_opacity=0.25),
            Dot(radius=0.09, color=YELLOW).move_to([-0.52, 0.27, 0]),
        ).move_to([-3.4, y, 0])
        right = VGroup(
            Square(side_length=0.9, color=PURPLE,
                   stroke_width=4, fill_color=PURPLE, fill_opacity=0.25),
            Dot(radius=0.09, color=YELLOW).move_to([-0.24, 0.24, 0]),
        ).move_to([3.4, y, 0])
        cap = Text(label, font_size=19, color=color)
        cap.move_to([0, y + 0.68, 0])
        return left, right, cap

    def construct(self):
        title = Text("path_arc：只改路径，不改朝向",
                     font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        rows = [
            self.row(1.75, "path_arc = 0 → 直线", GREY_A),
            self.row(0.05, "path_arc = 90° → 逆时针弧", GREEN_B),
            self.row(-1.65, "path_arc = -90° → 顺时针弧", ORANGE),
        ]
        for left, right, cap in rows:
            self.add(left, right, cap)
        self.play(FadeIn(title), run_time=0.5)
        self.wait(0.4)

        anims = [
            CyclicReplace(left, right, path_arc=a, run_time=2.6)
            for (left, right, _), a in zip(
                rows, (0, 90 * DEGREES, -90 * DEGREES)
            )
        ]
        self.play(*anims)
        self.wait(0.5)

        note = Text("黄点始终在各自形状的左上角 → 对象没有自转",
                    font_size=21, color=YELLOW)
        note.move_to([0, -2.85, 0])
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
