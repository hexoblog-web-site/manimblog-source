# -*- coding: utf-8 -*-
"""MoveAlongPath 与其他动画组合：沿路径移动同时自转。"""
from manim import *


class PathWithSpin(Scene):
    def construct(self):
        title = Text("组合动画：沿路径移动 + 自转", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        path = Circle(radius=2.4, color=GREY_B, stroke_width=2)
        car = Square(side_length=0.5, color=BLUE, fill_color=BLUE,
                     fill_opacity=0.6).move_to(path.get_start())
        self.add(title, path, car)

        note = Text("两个动画同时播放，互不干扰",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(
            MoveAlongPath(car, path),
            Rotate(car, angle=TAU),
            run_time=3.4,
            rate_func=linear,
        )
        self.wait(0.5)
