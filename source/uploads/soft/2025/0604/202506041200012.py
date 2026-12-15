# -*- coding: utf-8 -*-
"""Succession：严格串行，前一段结束、后一段才开始。"""
from manim import *


class SuccessionChain(Scene):
    def construct(self):
        title = Text("Succession：严格串行的动画链",
                     font_size=29, color=WHITE)
        title.to_edge(UP, buff=0.35)

        star = Star(color=YELLOW, stroke_width=6).scale(1.05).shift(LEFT * 4)
        self.add(star)
        note = Text("① 旋转 180°  →  ② 向右移动 8 个单位",
                    font_size=19, color=YELLOW).move_to([0, -2.9, 0])
        self.play(FadeIn(title), run_time=0.4)
        self.play(FadeIn(note), run_time=0.4)

        # Succession 默认 lag_ratio=1：前一个完成 100%，下一个才启动。
        self.play(
            Succession(
                Rotate(star, angle=PI, run_time=1.5),
                star.animate(run_time=1.5).shift(RIGHT * 8),
            ),
        )
        self.wait(0.9)
