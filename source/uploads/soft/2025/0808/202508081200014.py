# -*- coding: utf-8 -*-
# 差集 Difference
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> DifferenceDemo

from manim import *


class DifferenceDemo(Scene):
    def construct(self):
        title = Text("Difference：减法，与顺序有关", font_size=32).to_edge(UP)
        self.play(Write(title))

        a = Circle(radius=1.8, color=BLUE, fill_opacity=0.5).shift(LEFT * 0.9)
        b = Circle(radius=1.8, color=RED, fill_opacity=0.5).shift(RIGHT * 0.9)
        self.play(FadeIn(a), FadeIn(b))
        self.wait(0.4)

        # A - B 与 B - A 是两块不同的月牙
        ab = Difference(a, b, color=BLUE, fill_opacity=0.8).shift(LEFT * 2.6)
        ba = Difference(b, a, color=RED, fill_opacity=0.8).shift(RIGHT * 2.6)
        self.play(FadeIn(ab), FadeIn(ba), run_time=1.0)
        lab_ab = Text("A − B", font_size=22,
                      color=BLUE).move_to(ab.get_center() + DOWN * 2.4)
        lab_ba = Text("B − A", font_size=22,
                      color=RED).move_to(ba.get_center() + DOWN * 2.4)
        self.play(Write(lab_ab), Write(lab_ba))
        self.wait(0.6)

        note = Text("A − B ≠ B − A：顺序影响结果",
                    font_size=24, color=YELLOW).to_edge(DOWN, buff=0.3)
        self.play(Write(note), run_time=0.8)
        self.wait(1.0)
