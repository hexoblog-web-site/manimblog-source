# -*- coding: utf-8 -*-
"""011-S1：配置覆盖链——默认值 / manim.cfg / 命令行 -o -r --fps。Manim CE 0.22.1 实跑脚本。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class ConfigOverride(Scene):
    """把配置优先级画成一条链：默认 -> manim.cfg -> 命令行。"""

    def construct(self):
        title = Text("配置的覆盖顺序", font=CN, font_size=30, color=YELLOW_B).to_edge(
            UP, buff=0.45)
        sub = VGroup(
            Text("默认值 → ", font=CN, font_size=16, color=GRAY_B),
            Text("manim.cfg", font=MONO, font_size=16, color=GRAY_B),
            Text(" → 命令行", font=CN, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.14).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(sub), run_time=0.7)

        data = [
            ("① 默认 config", "1920x1080 / 60fps", BLUE_B),
            ("② manim.cfg", "frame_rate = 30", YELLOW_B),
            ("③ 命令行", "-o / -r / --fps", TEAL_B),
        ]
        cards = VGroup()
        for lab, val, col in data:
            box = RoundedRectangle(
                corner_radius=0.14, height=1.6, width=3.6,
                color=col, fill_color=col, fill_opacity=0.18, stroke_width=2,
            )
            body = VGroup(
                Text(lab, font=CN, font_size=18, color=col),
                Text(val, font=MONO, font_size=15, color=WHITE),
            ).arrange(DOWN, buff=0.18).move_to(box.get_center())
            cards.add(VGroup(box, body))
        cards.arrange(RIGHT, buff=0.85).shift(DOWN * 0.15)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.55)

        arr1 = Arrow(cards[0].get_right(), cards[1].get_left(),
                     buff=0.1, color=GRAY_B, stroke_width=2)
        arr2 = Arrow(cards[1].get_right(), cards[2].get_left(),
                     buff=0.1, color=GRAY_B, stroke_width=2)
        self.play(Create(arr1), Create(arr2), run_time=0.7)

        note = VGroup(
            Text("越靠右优先级越高；", font=CN, font_size=15, color=GRAY_B),
            Text("tempconfig", font=MONO, font_size=14, color=GRAY_B),
            Text(" 实测：with 内改、退出自动还原", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(DOWN, buff=0.42)
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.6)

        self.play(cards[2].animate.scale(1.07), run_time=0.45)
        self.play(cards[2].animate.scale(1 / 1.07), run_time=0.45)
        self.wait(1.4)
