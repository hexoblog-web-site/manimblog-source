# -*- coding: utf-8 -*-
"""rate_func 覆盖：先过速率函数，再套速度节点，两者叠加。"""
from manim import *


class RateFuncOverride(Scene):
    def construct(self):
        title = Text("rate_func 先作用，速度节点再叠加", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        en = Text("rate_func=linear  vs  smooth", font="Consolas",
                  font_size=20, color=GREY_B).next_to(title, DOWN,
                                                      buff=0.12)

        def row(y, color, tag):
            label = Text(tag, font="Consolas", font_size=19,
                         color=color).move_to([-5.6, y, 0])
            dot = Dot(radius=0.2, color=color).move_to([-4.3, y, 0])
            line = Line([-4.3, y, 0], [4.3, y, 0],
                        color=GREY_D, stroke_width=2)
            for k in range(9):
                x = -4.3 + k
                line.add(Line([x, y - 0.11, 0], [x, y + 0.11, 0],
                              color=GREY_D, stroke_width=1.5))
            return label, dot, line

        lab1, d1, rail1 = row(1.5, BLUE, "linear")
        lab2, d2, rail2 = row(-1.5, RED, "smooth")
        self.add(title, en, lab1, lab2, rail1, rail2, d1, d2)

        info = {0.3: 0.5, 0.7: 2}
        # 同场两个 ChangeSpeed：关掉 dt 影响以避开源码的单实例断言
        anim1 = ChangeSpeed(
            d1.animate(run_time=3).shift(RIGHT * 8.6),
            speedinfo=info, rate_func=linear,
            affects_speed_updaters=False,
        )
        anim2 = ChangeSpeed(
            d2.animate(run_time=3).shift(RIGHT * 8.6),
            speedinfo=info, rate_func=smooth,
            affects_speed_updaters=False,
        )
        note = Text("同一组速度节点，起始段节奏不一样",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(anim1, anim2)
        self.wait(0.6)
