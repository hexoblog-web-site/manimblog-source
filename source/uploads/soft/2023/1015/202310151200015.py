# -*- coding: utf-8 -*-
"""010-S3：输出文件在哪（media/videos 目录结构动画）。0.22.1 实跑。"""
from manim import *

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class OutputDirectoryTree(Scene):
    """逐行动画展开 media 目录树：videos / images / texts 各放什么。"""

    def construct(self):
        title = VGroup(
            Text("输出文件在哪：media 目录树", font=CN, font_size=29, color=BLUE_B),
            Text("  config.media_dir = ./media", font=MONO, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        rows = [
            ("media/", 0, YELLOW_B),
            ("  videos/FirstProject/480p15/FirstProject.mp4", 1, GREEN_B),
            ("  videos/FirstProject/1080p60/FirstProject.mp4", 1, BLUE_B),
            ("  images/FirstProject/FirstProject.png", 1, TEAL_B),
            ("  texts/  (LaTeX 缓存)", 1, YELLOW),
        ]
        shown = []
        for idx, (path, deep, col) in enumerate(rows):
            if idx == 4:
                t = VGroup(
                    Text("  texts/  (LaTeX ", font=MONO, font_size=17, color=col),
                    Text("缓存", font=CN, font_size=17, color=col),
                    Text(")", font=MONO, font_size=17, color=col),
                ).arrange(RIGHT, buff=0.04)
            else:
                t = Text(path, font=MONO, font_size=19 if deep == 0 else 17, color=col)
            t.move_to(UP * (1.95 - idx * 0.72) + LEFT * 1.5, aligned_edge=LEFT)
            shown.append(t)
            self.play(Write(t), run_time=0.5)

        box = SurroundingRectangle(VGroup(*shown), color=BLUE, buff=0.28, stroke_width=2)
        self.play(Create(box), run_time=0.5)

        tag = VGroup(
            Text("-qh", font=MONO, font_size=17, color=BLUE_B),
            Text(" 成片 → ", font=CN, font_size=17, color=BLUE_B),
            Text("1080p60", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.06).next_to(shown[2], RIGHT, buff=0.55)
        self.play(FadeIn(tag), run_time=0.5)

        tip = VGroup(
            Text("路径规律：", font=CN, font_size=15, color=GRAY_B),
            Text("media/videos/", font=MONO, font_size=15, color=GRAY_B),
            Text("<类名>", font=CN, font_size=15, color=GRAY_B),
            Text("/", font=MONO, font_size=15, color=GRAY_B),
            Text("<画质>", font=CN, font_size=15, color=GRAY_B),
            Text("/", font=MONO, font_size=15, color=GRAY_B),
            Text("<类名>", font=CN, font_size=15, color=GRAY_B),
            Text(".mp4", font=MONO, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(tip), run_time=0.5)

        extra = VGroup(
            Text("-s", font=MONO, font_size=14, color=YELLOW_B),
            Text(" 只存末帧到 ", font=CN, font_size=14, color=YELLOW_B),
            Text("images/", font=MONO, font_size=14, color=YELLOW_B),
            Text("   ·   ", font=CN, font_size=14, color=YELLOW_B),
            Text("-a", font=MONO, font_size=14, color=YELLOW_B),
            Text(" 渲染文件里所有 Scene", font=CN, font_size=14, color=YELLOW_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.16)
        self.play(FadeIn(extra), run_time=0.5)
        self.wait(1.4)
