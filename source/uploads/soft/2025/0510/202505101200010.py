# -*- coding: utf-8 -*-
"""Rotating 继承 Animation：每帧先复位到起点再按进度角旋转。"""
from manim import *


class RotatingSpin(Scene):
    def construct(self):
        title = Text("Rotating：持续旋转的叶片", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = VGroup(
            Text("每帧", font="STLiti", font_size=18, color=GREY_B),
            Text(" become(", font="Consolas", font_size=18, color=GREY_B),
            Text("起点", font="STLiti", font_size=18, color=GREY_B),
            Text(") → rotate(", font="Consolas", font_size=18,
                 color=GREY_B),
            Text("进度角", font="STLiti", font_size=18, color=GREY_B),
            Text(")", font="Consolas", font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.05)
        sub.next_to(title, DOWN, buff=0.12)
        b1 = Rectangle(height=0.2, width=2.0, color=BLUE_B)
        b2 = Rectangle(height=2.0, width=0.2, color=BLUE_D)
        blades = VGroup(b1, b2)
        hub = Dot(color=YELLOW, radius=0.16)
        self.add(title, sub, blades, hub)

        note = Text("angle=TAU 转一整圈，run_time=4 控制快慢",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(Rotating(blades, angle=TAU, axis=OUT,
                           about_point=blades.get_center(),
                           run_time=4.0), rate_func=linear)
        self.wait(0.5)
