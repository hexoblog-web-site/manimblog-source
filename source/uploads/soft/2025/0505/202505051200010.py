# -*- coding: utf-8 -*-
"""Flash：从中心向外射出一圈线，每根线走 ShowPassingFlash。"""
from manim import *


class FlashDemo(Scene):
    def construct(self):
        title = Text("放射闪烁：从中心射出光线", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("Flash · AnimationGroup", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN, buff=0.12)
        dot = Dot(color=BLUE, radius=0.14).move_to(UP * 1.6)
        circle = Circle(radius=1.0, color=BLUE)
        self.add(title, sub, dot, circle)

        note = Text("点：默认 12 根短线", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(Flash(dot, run_time=2.2))
        self.wait(0.3)

        note2 = Text("圆：24 根黄线，线长 0.6", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.play(Flash(circle, line_length=0.6, num_lines=24,
                        color=YELLOW, run_time=2.4))
        self.wait(0.3)

        note3 = Text("起点半径 1.25，线宽 6", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note2), run_time=0.2)
        self.play(FadeIn(note3), run_time=0.25)
        self.play(Flash(circle, flash_radius=1.25, line_stroke_width=6,
                        color=RED, run_time=2.4))
        self.wait(0.3)

        note4 = Text("时间窗 0.3，rush_into 节奏", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note3), run_time=0.2)
        self.play(FadeIn(note4), run_time=0.25)
        self.play(Flash(circle, time_width=0.3, rate_func=rush_into,
                        color=GREEN, run_time=2.6))
        self.wait(0.4)
