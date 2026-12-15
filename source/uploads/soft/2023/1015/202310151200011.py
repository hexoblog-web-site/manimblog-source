# -*- coding: utf-8 -*-
"""010-S2：运行命令与画质档位（-p 预览、-r 分辨率）。0.22.1 实跑。"""
from manim import *

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class RunCommandQuality(Scene):
    """命令行三件套：文件名 + 类名、-q 五档、-p 预览与 -r 覆盖分辨率。"""

    def construct(self):
        title = VGroup(
            Text("运行命令与画质档位", font=CN, font_size=30, color=BLUE_B),
            Text("  manim -pql  ...", font=MONO, font_size=18, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        left = RoundedRectangle(
            corner_radius=0.14, height=4.5, width=6.2,
            color=BLUE, fill_color=BLUE_E, fill_opacity=0.22, stroke_width=2,
        ).shift(LEFT * 3.35 + DOWN * 0.15)
        right = RoundedRectangle(
            corner_radius=0.14, height=4.5, width=6.2,
            color=TEAL, fill_color=TEAL_E, fill_opacity=0.18, stroke_width=2,
        ).shift(RIGHT * 3.35 + DOWN * 0.15)
        self.play(Create(left), Create(right), run_time=0.6)

        h1 = Text("命令拆解", font=CN, font_size=20, color=BLUE_B).move_to(left.get_top() + DOWN * 0.4)
        h2 = Text("画质五档（实测）", font=CN, font_size=20, color=TEAL_B).move_to(right.get_top() + DOWN * 0.4)
        self.play(FadeIn(h1, h2), run_time=0.4)

        c1 = Text("manim -pql scene.py FirstProject", font=MONO,
                  font_size=17, color=GREEN_B).move_to(left.get_center() + UP * 1.15)
        c2 = Text("-p  渲染后自动播放", font=CN, font_size=16, color=YELLOW_B).move_to(left.get_center() + UP * 0.4)
        c3 = VGroup(
            Text("-q", font=MONO, font_size=16, color=YELLOW_B),
            Text(" 选 ", font=CN, font_size=16, color=YELLOW_B),
            Text("l / m / h / p / k", font=MONO, font_size=16, color=YELLOW_B),
        ).arrange(RIGHT, buff=0.06).move_to(left.get_center() + DOWN * 0.35)
        c4 = VGroup(
            Text("-r 1920,1080", font=MONO, font_size=15, color=RED_B),
            Text("  覆盖分辨率", font=CN, font_size=15, color=RED_B),
        ).arrange(RIGHT, buff=0.06).move_to(left.get_center() + DOWN * 1.1)
        self.play(Write(c1), run_time=0.7)
        self.play(FadeIn(c2), FadeIn(c3), FadeIn(c4), run_time=0.6)

        tiers = [
            ("-ql", "854x480 15FPS"),
            ("-qm", "1280x720 30FPS"),
            ("-qh", "1920x1080 60FPS"),
            ("-qp", "2560x1440 60FPS"),
            ("-qk", "3840x2160 60FPS"),
        ]
        tgroup = VGroup(*[
            VGroup(
                Text(flag, font=MONO, font_size=17, color=YELLOW_B),
                Text(val, font=MONO, font_size=15, color=WHITE),
            ).arrange(RIGHT, buff=0.18)
            for flag, val in tiers
        ]).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to(right.get_center() + DOWN * 0.15)
        self.play(FadeIn(tgroup, shift=RIGHT * 0.15), run_time=0.8)

        note = VGroup(
            Text("记住：", font=CN, font_size=15, color=GRAY_B),
            Text("-pql", font=MONO, font_size=15, color=GRAY_B),
            Text(" 是「播放 + 低质量」合写；成片用 ", font=CN, font_size=15, color=GRAY_B),
            Text("-qh", font=MONO, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.4)
