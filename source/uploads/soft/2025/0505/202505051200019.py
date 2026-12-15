# -*- coding: utf-8 -*-
"""ShowPassingFlash：只显示描边上的一小段，像光沿笔画跑过。"""
from manim import *


class PassingFlashDemo(Scene):
    def construct(self):
        title = Text("扫光：一小段描边沿笔画跑", font="STLiti",
                     font_size=30).to_edge(UP, buff=0.35)
        sub = Text("ShowPassingFlash · ShowPartial", font="Consolas",
                   font_size=18, color=GREY_B).next_to(title, DOWN, buff=0.12)
        poly = RegularPolygon(n=5, color=GREY_B, stroke_width=6).scale(1.9)
        self.add(title, sub, poly)

        note = Text("time_width=0.2：光带很窄", font="STLiti",
                    font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.3)
        self.play(ShowPassingFlash(poly.copy().set_color(BLUE),
                                   time_width=0.2, run_time=2.4))
        self.wait(0.3)

        note2 = Text("time_width=0.6：光带变宽", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), run_time=0.2)
        self.play(FadeIn(note2), run_time=0.25)
        self.play(ShowPassingFlash(poly.copy().set_color(TEAL),
                                   time_width=0.6, run_time=2.4))
        self.wait(0.3)

        note3 = Text("time_width=1.5：几乎整条都在亮", font="STLiti",
                     font_size=19, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note2), run_time=0.2)
        self.play(FadeIn(note3), run_time=0.25)
        self.play(ShowPassingFlash(poly.copy().set_color(RED),
                                   time_width=1.5, run_time=2.6))
        self.wait(0.4)
