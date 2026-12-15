# -*- coding: utf-8 -*-
"""LaggedStartMap：把一个动画类批量映射到所有子对象。"""
from manim import *


class LaggedMapDemo(Scene):
    def construct(self):
        title = Text("LaggedStartMap：同一动画，批量逐个施加",
                     font_size=28, color=WHITE)
        title.to_edge(UP, buff=0.35)

        dots = VGroup(*[
            Dot(point=[-3.6 + i * 1.2, 0.8, 0], radius=0.19,
                color=BLUE_B)
            for i in range(7)
        ])
        note = Text("LaggedStartMap(ApplyMethod, dots, arg_creator, lag_ratio=0.15)",
                    font="Consolas", font_size=16, color=YELLOW)
        note.move_to([0, -1.6, 0])
        tip = Text("首参是动画类，不是函数；arg_creator 负责给每个子对象生成参数",
                   font_size=16, color=GREY_B).move_to([0, -2.5, 0])

        self.play(FadeIn(title), run_time=0.4)
        self.play(FadeIn(dots), run_time=0.5)
        self.play(FadeIn(note, tip), run_time=0.4)

        # 首参是动画类 ApplyMethod，arg_creator 返回 (方法, 参数...) 元组。
        self.play(
            LaggedStartMap(
                ApplyMethod, dots,
                lambda m: (m.set_color, YELLOW),
                lag_ratio=0.15,
                rate_func=there_and_back,
                run_time=2.6,
            ),
        )
        self.wait(0.8)
