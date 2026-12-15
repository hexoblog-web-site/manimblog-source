# -*- coding: utf-8 -*-
"""156-1 FadeToColor：只改颜色，描边填充文字一起渐变。"""
from manim import *


class ColorFade(Scene):
    def construct(self):
        title = Text("FadeToColor：只改颜色", font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        sq = Square(side_length=1.5, color=BLUE, stroke_width=8)
        sq.move_to([-4.3, 1.25, 0])
        ci = Circle(radius=0.75, color=BLUE, stroke_width=8,
                    fill_opacity=0.55)
        ci.move_to([0, 1.25, 0])
        tx = Text("Manim", font_size=62, color=BLUE)
        tx.move_to([4.3, 1.25, 0])

        lab_sq = Text("描边", font_size=19, color=GREY_B)
        lab_sq.next_to(sq, DOWN, buff=0.28)
        lab_ci = Text("描边 + 填充", font_size=19, color=GREY_B)
        lab_ci.next_to(ci, DOWN, buff=0.28)
        lab_tx = Text("文字", font_size=19, color=GREY_B)
        lab_tx.next_to(tx, DOWN, buff=0.28)

        self.play(FadeIn(title), run_time=0.5)
        self.play(
            FadeIn(sq, shift=UP * 0.2), FadeIn(ci, shift=UP * 0.2),
            FadeIn(tx, shift=UP * 0.2),
            FadeIn(lab_sq), FadeIn(lab_ci), FadeIn(lab_tx),
            run_time=0.9,
        )
        self.wait(0.7)

        self.play(
            FadeToColor(sq, YELLOW),
            FadeToColor(ci, RED),
            FadeToColor(tx, GREEN),
            run_time=2.2,
        )
        self.wait(0.5)

        cap1 = Text("颜色在变，位置和尺寸一点没动", font_size=22,
                    color=GREY_A)
        cap1.move_to([0, -0.45, 0])
        self.play(FadeIn(cap1, shift=UP * 0.12), run_time=0.6)
        self.wait(1.2)

        # 多色组会被统一设色
        g = VGroup(
            Square(side_length=0.9, color=RED, stroke_width=7,
                   fill_opacity=0.5),
            Circle(radius=0.45, color=GREEN, stroke_width=7,
                   fill_opacity=0.5),
        )
        g.arrange(RIGHT, buff=0.7).move_to([0, -2.05, 0])
        self.play(FadeIn(g, shift=UP * 0.2), run_time=0.7)
        self.wait(0.6)
        self.play(FadeToColor(g, BLUE), run_time=2.0)

        cap2 = Text("一个多色 VGroup 传进去，会被统一设成一个颜色",
                    font_size=21, color=ORANGE)
        cap2.to_edge(DOWN, buff=0.42)
        self.play(FadeIn(cap2, shift=UP * 0.12), run_time=0.6)
        self.wait(1.8)
