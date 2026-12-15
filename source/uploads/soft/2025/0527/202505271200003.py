# -*- coding: utf-8 -*-
"""ChangeSpeed 的基本用法：同一段位移，一个变速、一个匀速。"""
from manim import *


class SpeedVsUniform(Scene):
    def construct(self):
        title = Text("变速：速度节点", font="STLiti", font_size=30)
        title.to_edge(UP, buff=0.35)
        en = Text("ChangeSpeed  vs  uniform", font="Consolas",
                  font_size=20, color=GREY_B).next_to(title, DOWN, buff=0.12)

        def row(y, color, tag):
            label = Text(tag, font="Consolas", font_size=19,
                         color=color).move_to([-5.6, y, 0])
            dot = Dot(radius=0.2, color=color).move_to([-4.3, y, 0])
            line = Line([-4.3, y, 0], [4.3, y, 0], color=GREY_D,
                        stroke_width=2)
            for k in range(9):
                x = -4.3 + k
                line.add(Line([x, y - 0.11, 0], [x, y + 0.11, 0],
                              color=GREY_D, stroke_width=1.5))
            return label, dot, line

        lab1, d1, rail1 = row(1.5, BLUE, "ChangeSpeed")
        lab2, d2, rail2 = row(-1.5, RED, "uniform")
        self.add(title, en, lab1, lab2, rail1, rail2, d1, d2)

        info = {0.3: 0.2, 0.7: 3}
        vary = ChangeSpeed(
            d1.animate(run_time=3).shift(RIGHT * 8.6),
            speedinfo=info, rate_func=linear,
        )
        note = Text("蓝点慢—快—快，红点始终匀速",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(vary, d2.animate(run_time=vary.run_time).shift(RIGHT * 8.6))
        self.wait(0.6)
