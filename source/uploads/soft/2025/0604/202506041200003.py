# -*- coding: utf-8 -*-
"""AnimationGroup 的 lag_ratio：0 同起同止，0.5 错开。"""
from manim import *


class GroupVsLag(Scene):
    def construct(self):
        title = Text("AnimationGroup：lag_ratio 决定错开程度",
                     font_size=29, color=WHITE)
        title.to_edge(UP, buff=0.35)

        def row(y, tag):
            tag_text = Text(tag, font="Consolas", font_size=19,
                            color=GREY_B).move_to([-5.1, y, 0])
            sqs = VGroup(*[
                Square(0.62, color=BLUE_B, fill_color=BLUE_B,
                       fill_opacity=0.35, stroke_width=2)
                .move_to([-3.0 + i * 1.5, y, 0])
                for i in range(5)
            ])
            return tag_text, sqs

        tag0, sq0 = row(1.5, "lag=0")
        tag5, sq5 = row(-1.5, "lag=0.5")
        self.add(title, tag0, sq0, tag5, sq5)

        def make_anims(sqs, colors):
            return [
                sq.animate(run_time=1.6).set_fill(color, 0.85)
                for sq, color in zip(sqs, colors)
            ]

        colors = [RED_B, ORANGE, YELLOW, GREEN_B, TEAL_B]
        note = Text("上：5 个同时变；下：前一个过半，下一个才开始",
                    font_size=18, color=YELLOW).move_to([0, -3.05, 0])

        self.play(FadeIn(note), run_time=0.4)
        self.play(
            AnimationGroup(*make_anims(sq0, colors), lag_ratio=0),
            AnimationGroup(*make_anims(sq5, colors), lag_ratio=0.5),
            run_time=3.0,
        )
        self.wait(0.9)
