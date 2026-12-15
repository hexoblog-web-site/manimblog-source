# -*- coding: utf-8 -*-
"""044 场景1：-r 分辨率与 --fps 的覆盖关系，及输出目录命名规则。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class ResolutionAndFps(Scene):
    """处理顺序：quality → -r → --fps；目录名 = {height}p{frame_rate:g}。"""

    def construct(self):
        title = VGroup(
            Text("分辨率与帧率", font=CN, font_size=30, color=BLUE_B),
            Text("-r / --fps", font=MONO, font_size=17, color=BLUE_B),
            Text(" 谁覆盖谁", font=CN, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 三步流程
        steps = [
            ("-qh", "1920 x 1080", "60 fps", "1080p60", BLUE_B),
            ("-r 640,480", "640 x 480", "60 fps", "480p60", TEAL),
            ("--fps 24", "640 x 480", "24 fps", "480p24", PURPLE),
        ]
        panels = VGroup()
        for cli, res, fps, folder, col in steps:
            panel = VGroup(
                Text(cli, font=MONO, font_size=17, color=col),
                Text(res, font=MONO, font_size=16, color=WHITE),
                Text(fps, font=MONO, font_size=16, color=WHITE),
                Text("→ " + folder, font=MONO, font_size=16, color=col),
            ).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            bg = SurroundingRectangle(panel, color=col, buff=0.22,
                                      corner_radius=0.1, stroke_width=1.6)
            panels.add(VGroup(bg, panel))
        panels.arrange(RIGHT, buff=0.9).shift(UP * 0.35)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in panels],
                              lag_ratio=0.16), run_time=1.2)

        # 箭头
        ar1 = Arrow(panels[0].get_right() + RIGHT * 0.05,
                    panels[1].get_left() + LEFT * 0.05,
                    color=YELLOW, stroke_width=3, buff=0.0)
        ar2 = Arrow(panels[1].get_right() + RIGHT * 0.05,
                    panels[2].get_left() + LEFT * 0.05,
                    color=YELLOW, stroke_width=3, buff=0.0)
        self.play(GrowArrow(ar1), GrowArrow(ar2), run_time=0.6)

        order = VGroup(
            Text("处理顺序：", font=CN, font_size=16, color=GREY_A),
            Text("quality", font=MONO, font_size=16, color=BLUE_B),
            Text(" → ", font=MONO, font_size=16, color=GREY_A),
            Text("-r", font=MONO, font_size=16, color=TEAL),
            Text(" → ", font=MONO, font_size=16, color=GREY_A),
            Text("--fps", font=MONO, font_size=16, color=PURPLE),
            Text("，后者覆盖前者", font=CN, font_size=16, color=GREY_A),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 1.75)
        self.play(FadeIn(order), run_time=0.5)

        rule = VGroup(
            Text("目录名规则：", font=CN, font_size=15, color=GREY_A),
            Text('f"{pixel_height}p{frame_rate:g}"', font=MONO, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.35)
        self.play(FadeIn(rule), run_time=0.5)

        note = Text("-r 只在 16:9 不适用时用；平时 -qh 就够了",
                    font=CN, font_size=15, color=GREY_A).move_to(DOWN * 2.95)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.2)
