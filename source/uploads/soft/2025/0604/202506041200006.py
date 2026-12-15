# -*- coding: utf-8 -*-
"""LaggedStart：按 lag_ratio 逐个错开，run_time 是整段总时长。"""
from manim import *


class LaggedRhythm(Scene):
    def construct(self):
        title = Text("LaggedStart：逐行错开的节奏",
                     font_size=29, color=WHITE)
        title.to_edge(UP, buff=0.35)

        lines = VGroup(*[
            Text(t, font="STLiti", font_size=27, color=WHITE)
            for t in ["死去元知万事空", "但悲不见九州同",
                      "王师北定中原日", "家祭无忘告乃翁"]
        ]).arrange(DOWN, buff=0.42)

        note = Text("lag_ratio=0.25：上一行动到 25%，下一行启动",
                    font_size=18, color=YELLOW).move_to([0, -3.0, 0])
        self.play(FadeIn(title), run_time=0.4)
        self.play(FadeIn(note), run_time=0.4)

        # lag_ratio 控制相邻动画的错开比例；run_time 是整段总时长。
        self.play(
            LaggedStart(
                *[FadeIn(x, shift=RIGHT * 0.5) for x in lines],
                lag_ratio=0.25,
            ),
            run_time=3.2,
        )
        self.wait(1.0)
