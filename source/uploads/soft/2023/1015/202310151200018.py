# -*- coding: utf-8 -*-
"""010-S4：第一个完整作品（组合文字与图形的短动画）。0.22.1 实跑。"""
from manim import *

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class FirstCompleteWork(Scene):
    """把前四支串起来：写中文标题、Create 方形、animate 平移、Transform 变圆。"""

    def construct(self):
        title = VGroup(
            Text("第一个完整作品", font=CN, font_size=32, color=BLUE_B),
            Text("  Text + Create + .animate + Transform", font=MONO, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        sub = VGroup(
            Text("中文字 ", font=CN, font_size=18, color=YELLOW_B),
            Text("STLiti", font=MONO, font_size=18, color=YELLOW_B),
            Text("   +   代码 ", font=CN, font_size=18, color=YELLOW_B),
            Text("Consolas", font=MONO, font_size=18, color=YELLOW_B),
        ).arrange(RIGHT, buff=0.05).next_to(title, DOWN, buff=0.28)
        self.play(FadeIn(sub), run_time=0.5)

        sq = Square(side_length=1.9, color=GREEN, fill_opacity=0.35).shift(LEFT * 3.8 + DOWN * 0.35)
        self.play(Create(sq), run_time=0.8)

        lab1 = VGroup(
            Text("Create(square)", font=MONO, font_size=15, color=GREEN),
            Text(" 出现", font=CN, font_size=15, color=GREEN),
        ).arrange(RIGHT, buff=0.06).next_to(sq, UP, buff=0.28)
        self.play(FadeIn(lab1), run_time=0.4)

        circle = Circle(radius=1.0, color=BLUE, fill_opacity=0.55).shift(RIGHT * 3.8 + DOWN * 0.35)
        self.play(
            sq.animate.shift(RIGHT * 7.6),
            lab1.animate.shift(RIGHT * 7.6).set_color(BLUE),
            run_time=1.5,
        )
        self.play(Transform(sq, circle), run_time=1.5)

        cap = VGroup(
            Text("方形 ", font=CN, font_size=18, color=WHITE),
            Text("Square", font=MONO, font_size=18, color=GREEN),
            Text("  →  圆 ", font=CN, font_size=18, color=WHITE),
            Text("Circle", font=MONO, font_size=18, color=BLUE),
        ).arrange(RIGHT, buff=0.05).next_to(sq, DOWN, buff=0.3)
        self.play(FadeIn(cap), run_time=0.5)

        end = VGroup(
            Text("一个文件、一个 Scene、一条命令：", font=CN, font_size=16, color=GRAY_B),
            Text("manim -qh scene.py FirstProject", font=MONO, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.08).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(end), run_time=0.6)
        self.wait(1.6)
