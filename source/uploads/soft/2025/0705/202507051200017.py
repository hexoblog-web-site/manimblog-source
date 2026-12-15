# -*- coding: utf-8 -*-
"""156-5 逐字变换：按 submobject 顺序配对，数量不等会补齐。"""
from manim import *


class TextPieces(Scene):
    def construct(self):
        title = Text("文本也能逐字溶解", font_size=31, color=WHITE)
        title.to_edge(UP, buff=0.36)

        hello = VGroup(*[
            Text(ch, font_size=76, color=PURPLE) for ch in "Hello"
        ]).arrange(RIGHT, buff=0.10)
        hello.move_to([0, 0.85, 0])

        colors = [RED, ORANGE, BLUE, GREEN, YELLOW]
        sizes = [72, 52, 42, 52, 72]
        manim = VGroup(*[
            Text(ch, font_size=sizes[i], color=colors[i])
            for i, ch in enumerate("Manim")
        ]).arrange(RIGHT, buff=0.16)
        manim.move_to([0, 0.85, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in hello],
                              lag_ratio=0.12), run_time=1.2)
        self.wait(0.7)

        self.play(FadeTransformPieces(hello, manim), run_time=2.4)
        self.wait(0.4)

        cap1 = Text("H→M、e→a、l→n：按顺序配，不看字符内容",
                    font_size=21, color=GREY_A)
        cap1.move_to([0, -1.15, 0])
        self.play(FadeIn(cap1, shift=UP * 0.12), run_time=0.6)
        self.wait(1.6)

        # 数量不等：会复制子对象补齐
        self.play(FadeOut(manim), FadeOut(cap1), run_time=0.5)

        a = VGroup(*[
            Text(ch, font_size=62, color=PURPLE) for ch in "Hello"
        ]).arrange(RIGHT, buff=0.10)
        a.move_to([0, 0.95, 0])
        b = VGroup(*[
            Text(ch, font_size=62, color=TEAL_C) for ch in "Hello!"
        ]).arrange(RIGHT, buff=0.10)
        b.move_to([0, 0.95, 0])

        self.play(FadeIn(a), run_time=0.7)
        self.wait(0.5)
        self.play(FadeTransformPieces(a, b), run_time=2.2)

        cap2 = Text("5 个字符对 6 个字符：会复制一个子对象去补齐",
                    font_size=21, color=ORANGE)
        cap2.move_to([0, -1.15, 0])
        self.play(FadeIn(cap2, shift=UP * 0.12), run_time=0.6)
        self.wait(2.0)
