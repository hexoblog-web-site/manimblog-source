# -*- coding: utf-8 -*-
"""153-1 实证：ScaleInPlace 三档 factor，中心不动，负数镜像。"""
from manim import *


class ScaleBasics(Scene):
    def marker(self, x, y):
        h = Line([x - 0.20, y, 0], [x + 0.20, y, 0],
                 color=GREY_D, stroke_width=2)
        v = Line([x, y - 0.20, 0], [x, y + 0.20, 0],
                 color=GREY_D, stroke_width=2)
        return VGroup(h, v)

    def construct(self):
        title = Text("ScaleInPlace：原地缩放的三档",
                     font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        items = []
        for x, color, label in ((-4.0, BLUE, "×2.0"),
                                (0.0, YELLOW, "×0.5"),
                                (4.0, GREEN_B, "×-1.0")):
            box = VGroup(
                Square(side_length=0.9, color=color, stroke_width=5,
                       fill_color=color, fill_opacity=0.22),
                Dot(radius=0.075, color=WHITE).move_to([-0.24, 0.24, 0]),
            ).move_to([x, 0.85, 0])
            cap = Text(label, font_size=22, color=color)
            cap.move_to([x, -1.05, 0])
            items.append((box, cap, self.marker(x, 0.85)))

        note = Text("十字准星是缩放前的中心：三档都没有位移",
                    font_size=21, color=GREY_A)
        note.move_to([0, -1.95, 0])
        flip = Text("负数 factor 会把形状镜像翻转",
                    font_size=20, color=GREEN_B)
        flip.move_to([0, -2.65, 0])

        self.play(FadeIn(title), run_time=0.5)
        for box, cap, mark in items:
            self.play(FadeIn(box), FadeIn(cap), FadeIn(mark), run_time=0.6)
        self.wait(0.4)

        boxes = [it[0] for it in items]
        self.play(
            ScaleInPlace(boxes[0], 2.0),
            ScaleInPlace(boxes[1], 0.5),
            ScaleInPlace(boxes[2], -1.0),
            run_time=2.2,
        )
        self.play(FadeIn(note), FadeIn(flip), run_time=0.6)
        self.wait(1.2)
