# -*- coding: utf-8 -*-
"""153-4 实证：scale(0) 后对象消失且无法放大复活，只能 Restore。"""
from manim import *


class ShrinkRestore(Scene):
    def badge(self, text, color, y):
        box = RoundedRectangle(corner_radius=0.14, width=8.8, height=0.78,
                               stroke_color=color, stroke_width=2.2,
                               fill_color=color, fill_opacity=0.10)
        t = Text(text, font_size=21, color=color)
        g = VGroup(box, t).move_to([0, y, 0])
        return g

    def construct(self):
        title = Text("缩到 0 之后，还能放大回来吗？",
                     font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.38)

        sq = Square(side_length=1.5, color=GREEN_B, stroke_width=6,
                    fill_color=GREEN_B, fill_opacity=0.25).move_to([0, 1.60, 0])
        sq.save_state()
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(sq), run_time=0.6)

        b1 = self.badge("save_state() → ShrinkToCenter(sq)", BLUE, 0.05)
        self.play(FadeIn(b1), run_time=0.5)
        self.play(ShrinkToCenter(sq), run_time=1.4)

        b2 = self.badge("再 ScaleInPlace(sq, 3)：宽高仍是 0", RED, -0.90)
        self.play(FadeIn(b2), run_time=0.5)
        self.play(ScaleInPlace(sq, 3), run_time=1.0)

        b3 = self.badge("Restore(sq)：回到存档的形状和位置",
                        GREEN_B, -1.85)
        self.play(FadeIn(b3), run_time=0.5)
        self.play(Restore(sq), run_time=1.2)

        note = Text("所有点重合成一点后，再乘任何倍数还是那一点",
                    font_size=19, color=GREY_A)
        note.move_to([0, -2.85, 0])
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.2)
