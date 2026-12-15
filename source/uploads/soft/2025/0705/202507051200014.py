# -*- coding: utf-8 -*-
"""156-4 整体溶解 vs 逐块对应：FadeTransform 与 FadeTransformPieces。"""
from manim import *


class PiecesDemo(Scene):
    def construct(self):
        title = Text("整体融合，还是逐块对应", font_size=31, color=WHITE)
        title.to_edge(UP, buff=0.36)

        def build(x0):
            tiles = VGroup(*[
                Square(side_length=0.72, color=BLUE, stroke_width=6)
                for _ in range(4)
            ])
            tiles.arrange_in_grid(rows=2, cols=2, buff=0.30)
            tgts = VGroup(
                Circle(radius=0.34, color=YELLOW, stroke_width=6),
                Triangle(color=GREEN, stroke_width=6, radius=0.44),
                Star(outer_radius=0.42, color=RED, stroke_width=6),
                Square(side_length=0.60, color=PURPLE, stroke_width=6),
            )
            tgts.arrange(RIGHT, buff=0.46)
            tiles.move_to([x0, 0.45, 0])
            tgts.move_to([x0, 0.45, 0])
            return tiles, tgts

        t1, g1 = build(-3.45)
        t2, g2 = build(3.45)

        h1 = Text("FadeTransform", font_size=22, color=TEAL_C)
        h1.move_to([-3.45, 2.42, 0])
        h2 = Text("FadeTransformPieces", font_size=22, color=ORANGE)
        h2.move_to([3.45, 2.42, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(h1), FadeIn(h2), run_time=0.5)
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.8)
        self.wait(0.8)

        self.play(
            FadeTransform(t1, g1),
            FadeTransformPieces(t2, g2),
            run_time=2.8,
        )
        self.wait(0.5)

        c1 = Text("整块溶解，再整块浮现", font_size=18, color=GREY_B)
        c1.move_to([-3.45, -1.55, 0])
        c2 = Text("四块各自飞到自己的位置", font_size=18, color=GREY_B)
        c2.move_to([3.45, -1.55, 0])
        self.play(FadeIn(c1), FadeIn(c2), run_time=0.7)
        self.wait(0.8)

        cap = Text("终点一样，过程一个是整块、一个是四份",
                   font_size=21, color=GREY_A)
        cap.to_edge(DOWN, buff=0.34)
        self.play(FadeIn(cap, shift=UP * 0.12), run_time=0.6)
        self.wait(2.2)
