# -*- coding: utf-8 -*-
"""GrowFromCenter / GrowFromEdge：起点算法不同，其余走同一条 GrowFromPoint。"""
from manim import *


class GrowCenterVsEdge(Scene):
    def construct(self):
        title = Text("中心起点 vs 边缘起点", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("GrowFromCenter · GrowFromEdge", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.add(title, sub)

        top = Square(side_length=1.5, color=BLUE).shift(UP * 1.3 + LEFT * 0.1)
        bottom = Square(side_length=1.5, color=RED).shift(DOWN * 1.3 + RIGHT * 0.1)
        self.add(top, bottom)
        label_top = Text("Center：get_center()", font="Consolas",
                         font_size=17, color=BLUE).next_to(top, LEFT, buff=0.3)
        label_bottom = Text("Edge：get_critical_point(RIGHT)",
                            font="Consolas", font_size=15, color=RED
                            ).next_to(bottom, RIGHT, buff=0.25)
        self.add(label_top, label_bottom)

        note = Text("两者都继承 GrowFromPoint，只换起点", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(GrowFromCenter(top, point_color=YELLOW, run_time=2.8),
                  GrowFromEdge(bottom, RIGHT, point_color=YELLOW,
                               run_time=2.8))
        self.wait(0.5)
