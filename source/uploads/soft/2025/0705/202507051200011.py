# -*- coding: utf-8 -*-
"""156-3 stretch 与 dim_to_match：目标进场时被摆成多大。"""
from manim import *


class StretchOption(Scene):
    def construct(self):
        title = Text("目标进场时，先被摆成多大", font_size=31, color=WHITE)
        title.to_edge(UP, buff=0.36)

        rows = [2.05, 0.00, -2.05]
        modes = [
            {"stretch": True},
            {"stretch": False, "dim_to_match": 0},
            {"stretch": False, "dim_to_match": 1},
        ]
        labels = [
            ["stretch=True（默认）", "非等比拉伸到源的宽高"],
            ["stretch=False", "dim_to_match=0：按宽度"],
            ["stretch=False", "dim_to_match=1：按高度"],
        ]

        head_s = Text("起点", font_size=17, color=GREY_B)
        head_s.move_to([-4.90, 2.85, 0])
        head_t = Text("终点", font_size=17, color=GREY_B)
        head_t.move_to([1.90, 2.85, 0])

        anims = []
        ghosts = VGroup()
        notes = VGroup()
        for y, kw, lines in zip(rows, modes, labels):
            src = Rectangle(width=1.9, height=0.50, color=BLUE,
                            stroke_width=6).move_to([-4.90, y, 0])
            tgt = Circle(radius=0.60, color=YELLOW, stroke_width=6)
            tgt.move_to([1.90, y, 0])
            self.add(src)

            g = tgt.copy().replace(src, **kw)
            g.set_stroke(TEAL_C, 2.2).set_fill(opacity=0)
            ghosts.add(g)

            body = VGroup(*[
                Text(s, font_size=16, color=GREY_A) for s in lines
            ]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            body.move_to([2.90, y, 0], aligned_edge=LEFT)
            notes.add(body)

            anims.append(FadeTransform(src, tgt, **kw))

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(head_s), FadeIn(head_t), FadeIn(notes),
                  run_time=0.6)
        self.play(Create(ghosts), run_time=1.0)
        self.wait(1.0)

        self.play(FadeOut(ghosts), *anims, run_time=2.6)
        self.wait(0.4)

        # 变换结束后把源的轮廓淡淡留在原位，左侧不至于空掉
        keeps = VGroup(*[
            Rectangle(width=1.9, height=0.50, stroke_width=1.8)
            .set_stroke(GREY_D, 1.8).move_to([-4.90, y, 0])
            for y in rows
        ])
        self.play(FadeIn(keeps), run_time=0.7)
        self.wait(0.3)

        cap = Text("细线是目标刚进场时的样子：源头一下就走完了",
                   font_size=21, color=GREY_A)
        cap.to_edge(DOWN, buff=0.34)
        self.play(FadeIn(cap, shift=UP * 0.12), run_time=0.6)
        self.wait(2.0)
