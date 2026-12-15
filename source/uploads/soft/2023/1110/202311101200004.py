# -*- coding: utf-8 -*-
"""016-S0：什么是 Manim + 环境依赖图。Manim CE 0.22.1 实跑脚本。"""
from manim import *

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class WhatIsManim(Scene):
    """用依赖图讲清 Python / ffmpeg / LaTeX 三者与 Manim 的关系。"""

    def construct(self):
        title = VGroup(
            Text("什么是 Manim", font=CN, font_size=30, color=BLUE_B),
            Text("  ·  CE 0.22.1", font=MONO, font_size=19, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        intro = Text("用 Python 代码驱动数学动画的开源框架",
                     font=CN, font_size=19, color=WHITE).next_to(title, DOWN, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)
        self.play(FadeIn(intro), run_time=0.5)

        # 中心：Manim CE
        hub = RoundedRectangle(
            corner_radius=0.18, height=1.05, width=3.1,
            color=BLUE, fill_color=BLUE_E, fill_opacity=0.55, stroke_width=2,
        ).shift(UP * 0.15)
        hub_text = VGroup(
            Text("Manim", font=MONO, font_size=26, color=WHITE),
            Text(" 社区版", font=CN, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).move_to(hub.get_center())
        self.play(FadeIn(hub), FadeIn(hub_text), run_time=0.7)

        # 三个依赖块：Python（必需）、ffmpeg（导出）、LaTeX（公式）
        py = RoundedRectangle(
            corner_radius=0.14, height=1.0, width=2.5,
            color=GREEN, fill_color=GREEN_E, fill_opacity=0.4,
        ).move_to(LEFT * 4.4 + UP * 0.9)
        py_text = VGroup(
            Text("Python", font=MONO, font_size=22, color=GREEN_B),
            Text("  必需", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.08).move_to(py.get_center())

        ff = RoundedRectangle(
            corner_radius=0.14, height=1.0, width=2.5,
            color=TEAL, fill_color=TEAL_E, fill_opacity=0.4,
        ).move_to(RIGHT * 4.4 + UP * 0.9)
        ff_text = VGroup(
            Text("ffmpeg", font=MONO, font_size=22, color=TEAL_B),
            Text("  导出", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.08).move_to(ff.get_center())

        tex = RoundedRectangle(
            corner_radius=0.14, height=1.0, width=2.5,
            color=ORANGE, fill_color=ORANGE, fill_opacity=0.4,
        ).shift(DOWN * 1.75)
        tex_text = VGroup(
            Text("LaTeX", font=MONO, font_size=22, color=YELLOW_B),
            Text("  公式", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.08).move_to(tex.get_center())

        self.play(FadeIn(py), FadeIn(py_text), run_time=0.6)
        self.play(FadeIn(ff), FadeIn(ff_text), run_time=0.6)
        self.play(FadeIn(tex), FadeIn(tex_text), run_time=0.6)

        a1 = Arrow(py.get_right(), hub.get_left(), buff=0.12, color=GREEN_B, stroke_width=2.5)
        a2 = Arrow(ff.get_left(), hub.get_right(), buff=0.12, color=TEAL_B, stroke_width=2.5)
        a3 = Arrow(tex.get_top(), hub.get_bottom(), buff=0.12, color=YELLOW_B, stroke_width=2.5)
        self.play(Create(a1), Create(a2), Create(a3), run_time=0.9)

        note = VGroup(
            Text("Python 是核心，", font=CN, font_size=16, color=YELLOW_B),
            Text("ffmpeg", font=MONO, font_size=16, color=YELLOW_B),
            Text(" 管导出 mp4，", font=CN, font_size=16, color=YELLOW_B),
            Text("LaTeX", font=MONO, font_size=16, color=YELLOW_B),
            Text(" 只管数学公式", font=CN, font_size=16, color=YELLOW_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.6)
        self.wait(1.6)
