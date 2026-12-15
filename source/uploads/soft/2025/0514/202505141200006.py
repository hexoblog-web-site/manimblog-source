# -*- coding: utf-8 -*-
"""同一路径上 linear 与 smooth 对照：速度由 rate_func 决定。"""
from manim import *


class PathSpeed(Scene):
    def construct(self):
        title = Text("速度藏在 rate_func 里", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = VGroup(
            Text("MoveAlongPath", font="Consolas", font_size=19,
                 color=GREY_B),
            Text("没有", font="STLiti", font_size=19, color=GREY_B),
            Text("speed", font="Consolas", font_size=19, color=GREY_B),
            Text("参数", font="STLiti", font_size=19, color=GREY_B),
        ).arrange(RIGHT, buff=0.12)
        sub.next_to(title, DOWN, buff=0.12)

        def row(y, color, tag):
            label = Text(tag, font="Consolas", font_size=18,
                         color=color).move_to([-5.5, y, 0])
            line = Line([-4.3, y, 0], [4.3, y, 0],
                        color=GREY_D, stroke_width=2)
            dot = Dot(color=color, radius=0.2).move_to([-4.3, y, 0])
            return label, line, dot

        lab1, line1, d1 = row(1.5, BLUE, "linear")
        lab2, line2, d2 = row(-1.5, RED, "smooth")
        self.add(title, sub, lab1, line1, d1, lab2, line2, d2)

        note = Text("上排匀速前进，下排两头慢中间快",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        # rate_func 写进各自动画，才能一条匀速一条两头慢
        anim1 = MoveAlongPath(d1, line1)
        anim1.rate_func = linear
        anim2 = MoveAlongPath(d2, line2)
        anim2.rate_func = smooth
        self.play(anim1, anim2, run_time=3.0)
        self.wait(0.4)
