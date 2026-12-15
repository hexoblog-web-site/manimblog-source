# -*- coding: utf-8 -*-
"""155-3 实证：tear_down 里写的 play 真的会出帧。"""
from manim import *


class TearDownPlay(Scene):
    def construct(self):
        title = Text("钩子里的动画，真的不会渲染吗？",
                     font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        claim = Text("原文说：setup / tear_down 里的动画不会被渲染",
                     font_size=22, color=ORANGE)
        claim.move_to([0, 0.95, 0])

        line1 = Line([-3.9, 1.28, 0], [-3.55, 0.62, 0],
                     color=RED, stroke_width=3)
        line2 = Line([-3.55, 1.28, 0], [-3.9, 0.62, 0],
                     color=RED, stroke_width=3)

        fact = Text("实测：两个钩子里的 play() 都正常出帧",
                    font_size=22, color=GREEN_B)
        fact.move_to([0, -0.25, 0])

        hint = Text("注意看最后一帧——下面这行字由 tear_down() 播出来",
                    font_size=19, color=GREY_A)
        hint.move_to([0, -1.20, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(claim), run_time=0.6)
        self.play(Create(line1), Create(line2), run_time=0.5)
        self.play(FadeIn(fact, shift=UP * 0.12), run_time=0.7)
        self.play(FadeIn(hint), run_time=0.6)
        self.wait(1.0)

    def tear_down(self):
        print("[tear_down] 播最后一帧")
        badge = RoundedRectangle(corner_radius=0.15, width=8.2, height=0.95,
                                 stroke_color=GREEN_B, stroke_width=3,
                                 fill_color=GREEN_B, fill_opacity=0.15)
        text = Text("tear_down() 里的 FadeIn 真的播了",
                    font_size=25, color=GREEN_B)
        group = VGroup(badge, text).move_to([0, -2.55, 0])
        self.play(FadeIn(group, shift=UP * 0.25), run_time=1.0)
