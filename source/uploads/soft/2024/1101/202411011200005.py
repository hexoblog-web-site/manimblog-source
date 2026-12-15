# -*- coding: utf-8 -*-
"""099-1 arrange 基本功：三个圆水平 / 垂直排列，整体居中。"""
from manim import *


def mix(code, cn, size=19, c1=YELLOW, c2=GREY_B):
    a = Text(code, font="Consolas", font_size=size, color=c1)
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    return VGroup(a, b).arrange(RIGHT, buff=0.14, aligned_edge=DOWN)


class ArrangeBasics(Scene):
    def construct(self):
        title = Text("arrange：一行代码排好多个对象", font="STLiti",
                     font_size=31, color=WHITE).to_edge(UP, buff=0.42)

        circles = VGroup(*[
            Circle(radius=0.6, color=c).set_fill(c, opacity=0.5)
            for c in (RED, GREEN, BLUE)
        ])
        circles.arrange(RIGHT, buff=0.4)

        sub = mix("VGroup(...).arrange(RIGHT, buff=0.4)",
                  "水平排列，整体居中", 19, TEAL).next_to(title, DOWN, buff=0.3)

        note = Text("arrange 把每个对象 next_to 前一个，再整体居中",
                    font="STLiti", font_size=19, color=GREY_A
                    ).to_edge(DOWN, buff=0.5)

        self.play(FadeIn(title), FadeIn(sub), run_time=0.6)
        self.play(FadeIn(circles), run_time=0.9)
        self.play(FadeIn(note), run_time=0.5)
        self.play(circles.animate.arrange(DOWN, buff=0.4), run_time=1.6)
        self.wait(1.0)
