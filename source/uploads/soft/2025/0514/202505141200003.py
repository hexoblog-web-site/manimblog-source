# -*- coding: utf-8 -*-
"""MoveAlongPath：点沿椭圆路径移动，匀速靠 rate_func=linear。"""
from manim import *


class PathUniform(Scene):
    def construct(self):
        title = Text("MoveAlongPath：沿椭圆轨道移动", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sun = Dot(color=YELLOW, radius=0.4)
        path = Ellipse(width=7.0, height=3.4, color=GREY_B,
                       stroke_width=3)
        planet = Dot(color=BLUE, radius=0.2).move_to(path.get_start())
        self.add(title, sun, path, planet)

        note = Text("路径是 VMobject，点按比例取路径上的位置",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(MoveAlongPath(planet, path),
                  run_time=3.6, rate_func=linear)
        self.wait(0.5)
