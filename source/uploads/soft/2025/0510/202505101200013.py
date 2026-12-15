# -*- coding: utf-8 -*-
"""Rotating 的 angle 与 rate_func：半圈/整圈与匀速/摆动对照。"""
from manim import *


class RotatingAngle(Scene):
    def construct(self):
        title = Text("Rotating 的 angle 与 rate_func", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = VGroup(
            Text("angle ", font="Consolas", font_size=18, color=GREY_B),
            Text("默认", font="STLiti", font_size=18, color=GREY_B),
            Text(" TAU, rate_func ", font="Consolas", font_size=18,
                 color=GREY_B),
            Text("默认", font="STLiti", font_size=18, color=GREY_B),
            Text(" linear", font="Consolas", font_size=18, color=GREY_B),
        ).arrange(RIGHT, buff=0.04)
        sub.next_to(title, DOWN, buff=0.12)

        def row(y, color, tag, angle, rf):
            label = Text(tag, font="Consolas", font_size=17,
                         color=color).move_to([-5.3, y, 0])
            bar = Rectangle(height=0.28, width=1.6, color=color,
                            fill_color=color, fill_opacity=0.5)
            bar.move_to([-3.6, y, 0])
            anim = Rotating(bar, angle=angle, about_point=bar.get_left(),
                            rate_func=rf)
            return label, bar, anim

        lab1, bar1, a1 = row(1.5, BLUE, "angle=PI linear", PI, linear)
        lab2, bar2, a2 = row(-1.5, RED, "angle=PI wiggle", PI, wiggle)
        self.add(title, sub, lab1, bar1, lab2, bar2)

        note = Text("上排匀速摆半圈，下排 wiggle 来回摆",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(a1, a2, run_time=3.0)
        self.wait(0.5)
