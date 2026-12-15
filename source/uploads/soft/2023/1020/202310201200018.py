# -*- coding: utf-8 -*-
"""011-S4：常见坑——LaTeX 中文、输出路径、缓存。Manim CE 0.22.1 实跑脚本。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class PitfallsAndPaths(Scene):
    """三个高频坑 + 真实目录树，中文与代码分字体渲染。"""

    def construct(self):
        title = Text("常见坑与输出路径", font=CN, font_size=30, color=RED_B).to_edge(
            UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        rows = VGroup(
            VGroup(
                Text("① 公式报错：需装 ", font=CN, font_size=16, color=YELLOW_B),
                Text("LaTeX", font=MONO, font_size=16, color=YELLOW_B),
                Text(" (TinyTeX)", font=MONO, font_size=13, color=GRAY_B),
            ).arrange(RIGHT, buff=0.04),
            VGroup(
                Text("② 中文白方块：指定 font=", font=CN, font_size=16, color=YELLOW_B),
                Text("STLiti", font=MONO, font_size=16, color=YELLOW_B),
            ).arrange(RIGHT, buff=0.04),
            VGroup(
                Text("③ 找不到输出：看 ", font=CN, font_size=16, color=YELLOW_B),
                Text("media/videos/", font=MONO, font_size=15, color=YELLOW_B),
            ).arrange(RIGHT, buff=0.04),
        ).arrange(DOWN, buff=0.62, aligned_edge=LEFT).move_to(LEFT * 2.7 + DOWN * 0.1)
        for row in rows:
            self.play(FadeIn(row, shift=RIGHT * 0.15), run_time=0.6)

        tree = Text(
            "project/\n"
            "  main.py\n"
            "  manim.cfg\n"
            "  media/\n"
            "    videos/  <- mp4\n"
            "    texts/   <- Text cache\n"
            "    Tex/     <- formula cache",
            font=MONO, font_size=14, line_spacing=0.85,
            color=WHITE, should_center=False,
        )
        box = SurroundingRectangle(tree, color=TEAL, buff=0.28, corner_radius=0.08)
        group = VGroup(box, tree).move_to(RIGHT * 3.3 + DOWN * 0.1)
        self.play(FadeIn(group), run_time=0.8)

        note = VGroup(
            Text("改了源码没变化？检查 ", font=CN, font_size=15, color=GRAY_B),
            Text("config.disable_caching", font=MONO, font_size=14, color=GRAY_B),
            Text("（默认 False）", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(DOWN, buff=0.38)
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.6)
        self.wait(1.6)
