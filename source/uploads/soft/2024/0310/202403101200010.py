# -*- coding: utf-8 -*-
"""044 场景2：--format 各格式、-s 末帧、-o 文件名与输出目录结构。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class OutputFormat(Scene):
    """--format mp4/gif/png、-s 末帧、-o 自定义名；0.22.1 里 -i/-f 已移除。"""

    def construct(self):
        title = VGroup(
            Text("输出格式与文件名", font=CN, font_size=30, color=BLUE_B),
            Text("  --format / -s / -o", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        cats = [
            ("--format=mp4", ".mp4", "默认视频", BLUE_B),
            ("--format=gif", ".gif", "动图", TEAL),
            ("-s / --format=png", ".png", "只存末帧", PURPLE),
            ("-o myout", "myout.mp4", "自定义文件名", ORANGE),
        ]
        cards = VGroup()
        for cli, ext, note, col in cats:
            card = VGroup(
                Text(cli, font=MONO, font_size=16, color=col),
                Text(ext, font=MONO, font_size=20, color=WHITE),
                Text(note, font=CN, font_size=14, color=GREY_A),
            ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            bg = SurroundingRectangle(card, color=col, buff=0.2,
                                      corner_radius=0.1, stroke_width=1.5)
            cards.add(VGroup(bg, card))
        cards.arrange(RIGHT, buff=0.55).shift(UP * 0.75)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in cards],
                              lag_ratio=0.13), run_time=1.2)

        # 输出目录树
        tree = VGroup(
            Text("默认输出目录：", font=CN, font_size=16, color=YELLOW),
            Text("media/videos/<script>/<quality>/<Scene>.mp4",
                 font=MONO, font_size=15, color=WHITE),
            Text("media/images/<script>/<Scene>.png   (-s)",
                 font=MONO, font_size=15, color=WHITE),
        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to(DOWN * 1.05)
        treebox = SurroundingRectangle(tree, color=GREY_B, buff=0.22,
                                       corner_radius=0.1, stroke_width=1.2)
        self.play(FadeIn(VGroup(treebox, tree)), run_time=0.6)

        note = VGroup(
            Text("0.22.1 已移除 ", font=CN, font_size=15, color=GREY_A),
            Text("-i", font=MONO, font_size=15, color=RED),
            Text(" 和 ", font=CN, font_size=15, color=GREY_A),
            Text("-f", font=MONO, font_size=15, color=RED),
            Text("：动图用 --format=gif，文件浏览器用 --show_in_file_browser",
                 font=CN, font_size=15, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.85)
        self.play(FadeIn(note, shift=UP * 0.08), run_time=0.6)
        self.wait(2.2)
