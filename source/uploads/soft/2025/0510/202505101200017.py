# -*- coding: utf-8 -*-
"""组合：Rotate 开门到指定角度，再用 Rotating 在门口摆动。"""
from manim import *


class BothTogether(Scene):
    def construct(self):
        title = Text("组合：Rotate 开门 + Rotating 摆动", font="STLiti",
                     font_size=29).to_edge(UP, buff=0.35)
        door = Rectangle(height=2.6, width=1.6, color=BLUE,
                         fill_color=YELLOW, fill_opacity=0.2)
        door.move_to(DOWN * 0.8 + LEFT * 0.8)
        frame = Line(UP * 1.2, DOWN * 2.0, color=GREEN, stroke_width=2)
        self.add(title, frame, door)

        note = Text("先把门转到开门位，再让它小幅摆动",
                    font="STLiti", font_size=19, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.play(
            Rotate(door, axis=UP, angle=PI / 3,
                   about_point=door.get_bottom(), rate_func=rush_into),
            run_time=1.6,
        )
        self.play(
            Rotating(door, axis=UP, angle=PI / 8,
                     about_point=door.get_bottom(), run_time=2.4,
                     rate_func=wiggle),
        )
        self.wait(0.5)
