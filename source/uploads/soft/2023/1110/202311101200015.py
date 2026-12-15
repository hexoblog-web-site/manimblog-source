# -*- coding: utf-8 -*-
"""016-S3：第一次渲染命令与画质档位 -ql/-qm/-qh。Manim CE 0.22.1 实跑脚本。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class RenderQuality(Scene):
    """把渲染命令拆成四段，再用 0.22.1 实测的画质表讲清档位。"""

    def construct(self):
        title = VGroup(
            Text("第一次渲染：画质档位", font=CN, font_size=29, color=YELLOW_B),
            Text("  -ql / -qm / -qh", font=MONO, font_size=17, color=GRAY_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        # 命令条：逐段出现
        cmd_parts = [
            ("manim", WHITE), (" -pql ", YELLOW_B),
            ("scene.py", GREEN_B), (" HelloManim", BLUE_B),
        ]
        cmd = VGroup(*[
            Text(s, font=MONO, font_size=23, color=c) for s, c in cmd_parts
        ]).arrange(RIGHT, buff=0.02).move_to(UP * 1.65)
        cmd_bg = SurroundingRectangle(cmd, color=GRAY_B, buff=0.22, corner_radius=0.1)
        self.play(FadeIn(cmd_bg), run_time=0.4)
        for part in cmd:
            self.play(FadeIn(part, shift=UP * 0.1), run_time=0.35)

        # 三段注解：中英拆成 VGroup
        notes = VGroup(
            VGroup(
                Text("-p ", font=MONO, font_size=16, color=YELLOW_B),
                Text("渲染后预览", font=CN, font_size=16, color=WHITE),
            ).arrange(RIGHT, buff=0.05),
            VGroup(
                Text("-ql ", font=MONO, font_size=16, color=YELLOW_B),
                Text("低画质快速检查", font=CN, font_size=16, color=WHITE),
            ).arrange(RIGHT, buff=0.05),
            VGroup(
                Text("scene.py ", font=MONO, font_size=16, color=GREEN_B),
                Text("脚本  /  ", font=CN, font_size=16, color=WHITE),
                Text("HelloManim", font=MONO, font_size=16, color=BLUE_B),
                Text(" 类名", font=CN, font_size=16, color=WHITE),
            ).arrange(RIGHT, buff=0.05),
        ).arrange(RIGHT, buff=0.5).next_to(cmd_bg, DOWN, buff=0.32)
        self.play(FadeIn(notes), run_time=0.7)

        # 实测画质表（tempconfig 实跑 0.22.1）
        cards = VGroup()
        for flag, res, fps, col in [
            ("-ql", "854x480", "15 fps", BLUE_B),
            ("-qm", "1280x720", "30 fps", TEAL_B),
            ("-qh", "1920x1080", "60 fps", YELLOW_B),
        ]:
            card = VGroup(
                Text(flag, font=MONO, font_size=24, color=col),
                Text(res, font=MONO, font_size=15, color=WHITE),
                Text(fps, font=MONO, font_size=14, color=GRAY_B),
            ).arrange(DOWN, buff=0.14)
            card.box = SurroundingRectangle(card, color=col, buff=0.22, corner_radius=0.08)
            cards.add(VGroup(card, card.box))
        cards.arrange(RIGHT, buff=0.85).shift(DOWN * 0.95)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.6)

        self.play(cards[2].animate.scale(1.08), run_time=0.5)
        self.play(cards[2].animate.scale(1 / 1.08), run_time=0.5)

        note = VGroup(
            Text("实测默认 high_quality = ", font=CN, font_size=15, color=GRAY_B),
            Text("1920x1080 / 60fps", font=MONO, font_size=15, color=GRAY_B),
            Text("；本系列成品视频用 -qh --fps 60", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.32)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.4)
