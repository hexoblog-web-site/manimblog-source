# -*- coding: utf-8 -*-
"""010-S1：animate 语法入门（.animate.shift 与 Create）。0.22.1 实跑。"""
from manim import *

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class AnimateShiftCreate(Scene):
    """用 .animate.shift 平移、Create 描边；实测 0.22.1 没有 Shift 类。"""

    def construct(self):
        title = VGroup(
            Text("animate 语法：shift 与 Create", font=CN, font_size=29, color=BLUE_B),
            Text("  0.22.1", font=MONO, font_size=18, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        sq = Square(side_length=1.5, color=GREEN, fill_opacity=0.25).shift(UP * 1.35 + LEFT * 3.6)
        sq_tag = VGroup(
            Text("Square", font=MONO, font_size=16, color=GREEN),
            Text(" 起点", font=CN, font_size=15, color=GREEN),
        ).arrange(RIGHT, buff=0.06).next_to(sq, DOWN, buff=0.22)
        self.play(Create(sq), FadeIn(sq_tag), run_time=0.8)

        code = Text("mobject.animate.shift(RIGHT * 3)", font=MONO,
                    font_size=19, color=YELLOW_B).move_to(UP * 1.35 + RIGHT * 2.9)
        self.play(Write(code), run_time=0.7)
        self.play(sq.animate.shift(RIGHT * 3).set_color(YELLOW), run_time=1.6)

        ci = Circle(radius=0.75, color=TEAL, fill_opacity=0.2).shift(DOWN * 1.35 + LEFT * 3.6)
        ci_tag = VGroup(
            Text("Create(circle)", font=MONO, font_size=16, color=TEAL),
            Text(" 描边出现", font=CN, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.06).next_to(ci, UP, buff=0.22)
        self.play(Create(ci), FadeIn(ci_tag), run_time=1.0)

        fact = VGroup(
            Text("实测：0.22.1 顶层没有 ", font=CN, font_size=16, color=RED_B),
            Text("Shift", font=MONO, font_size=16, color=RED_B),
            Text(" 类；平移用 ", font=CN, font_size=16, color=RED_B),
            Text(".animate.shift(...)", font=MONO, font_size=16, color=RED_B),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 1.35 + RIGHT * 2.6)
        self.play(FadeIn(fact, shift=UP * 0.1), run_time=0.6)

        tip = VGroup(
            Text("动画参数写在 ", font=CN, font_size=15, color=GRAY_B),
            Text("animate(run_time=2)", font=MONO, font_size=15, color=GRAY_B),
            Text(" 里，实测存进 ", font=CN, font_size=15, color=GRAY_B),
            Text("anim_args", font=MONO, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.32)
        self.play(FadeIn(tip), run_time=0.6)
        self.wait(1.4)
