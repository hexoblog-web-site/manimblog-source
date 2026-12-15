# -*- coding: utf-8 -*-
"""about_point：绕自身中心 vs 绕原点，旋转中心不同结果完全不同。"""
from manim import *


class RotateCenter(Scene):
    def construct(self):
        title = Text("旋转中心：about_point 决定绕哪转", font="STLiti",
                     font_size=29).to_edge(UP, buff=0.35)
        sub = Text("about_point / about_edge", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN,
                                                       buff=0.12)

        def row(y, color, tag):
            label = Text(tag, font="STLiti", font_size=17,
                         color=color).move_to([-5.3, y, 0])
            bar = Rectangle(height=0.3, width=2.2, color=color,
                            fill_color=color, fill_opacity=0.5)
            bar.move_to([-3.6, y, 0])
            return label, bar

        lab1, bar1 = row(1.5, BLUE, "绕自身中心")
        lab2, bar2 = row(-1.5, RED, "绕左端点")
        pivot = Dot(color=GREY_B, radius=0.09).move_to(bar2.get_left())
        self.add(title, sub, lab1, bar1, lab2, bar2, pivot)

        note = Text("上排原地转，下排绕左端画圆", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(
            Rotate(bar1, angle=TAU, rate_func=linear),
            Rotate(bar2, angle=TAU, about_point=bar2.get_left(),
                   rate_func=linear),
            run_time=3.0,
        )
        self.wait(0.5)
