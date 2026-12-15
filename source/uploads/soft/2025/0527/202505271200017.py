# -*- coding: utf-8 -*-
"""AnimationGroup 套 ChangeSpeed：整组共享一条时间映射。"""
from manim import *


class GroupSharedCurve(Scene):
    def construct(self):
        title = Text("动画组：共享同一条变速曲线", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        en = Text("AnimationGroup + ChangeSpeed", font="Consolas",
                  font_size=20, color=GREY_B).next_to(title, DOWN,
                                                      buff=0.12)

        def row(y, color, tag):
            label = Text(tag, font="Consolas", font_size=19,
                         color=color).move_to([-5.6, y, 0])
            line = Line([-4.3, y, 0], [4.3, y, 0], color=color,
                        stroke_width=6)
            return label, line

        lab1, l1 = row(1.5, BLUE, "line A")
        lab2, l2 = row(-1.5, RED, "line B")
        self.add(title, en, lab1, lab2, l1, l2)

        group = AnimationGroup(
            l1.animate(run_time=2.5).set_color(YELLOW),
            l2.animate(run_time=2.5).set_color(GREEN),
        )
        note = Text("两条线同时开始、同时结束，节奏一致",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(ChangeSpeed(
            group, speedinfo={0.25: 0.4, 0.6: 2, 1: 0.6},
            rate_func=linear,
        ))
        self.wait(0.6)
