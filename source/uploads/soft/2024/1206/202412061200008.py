# -*- coding: utf-8 -*-
import math
"""107-2 get_corner 的八个方向与中心：方向叠加给出角/边中点。"""
from manim import *


class CornerDirections(Scene):
    def construct(self):
        title = Text("get_corner：八个方向 + 中心", font="STLiti",
                     font_size=31, color=WHITE).to_edge(UP, buff=0.42)

        rect = Rectangle(width=6, height=3.6, color=BLUE)
        rect.set_fill(BLUE, opacity=0.22).shift(DOWN * 0.15)
        dirs = [
            (UP + LEFT, "UL"), (UP, "UP"), (UP + RIGHT, "UR"),
            (RIGHT, "R"), (DOWN + RIGHT, "DR"), (DOWN, "DOWN"),
            (DOWN + LEFT, "DL"), (LEFT, "L"),
        ]
        dots = VGroup()
        for direction, name in dirs:
            p = rect.get_corner(direction)
            dot = Dot(p, color=YELLOW, radius=0.075)
            lab = Text(name, font="Consolas", font_size=15, color=WHITE
                       ).next_to(p, direction * 0.8, buff=0.06)
            dots.add(VGroup(dot, lab))

        center = Dot(rect.get_center(), color=RED, radius=0.1)
        clab = Text("ORIGIN → center", font="Consolas", font_size=16,
                    color=RED).next_to(center, UP, buff=0.16)

        note = Text("八方向给角点或边中点；传 ORIGIN 得到中心",
                    font="STLiti", font_size=18, color=GREY_A
                    ).to_edge(DOWN, buff=0.42)

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(rect), run_time=0.8)
        self.play(FadeIn(dots), run_time=1.0)
        self.play(FadeIn(center, clab, note), run_time=0.6)
        self.wait(1.4)
