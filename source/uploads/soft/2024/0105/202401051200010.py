# -*- coding: utf-8 -*-
"""029 场景2：标签——LabeledDot 的 label，中文要包成 Text。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class DotLabel(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("点怎么画 ③ 标签：LabeledDot", font=CN, font_size=30,
                 color=YELLOW, warn_missing_font=False),
            Text("label=Text(...) / str", font=MONO, font_size=17,
                 color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.45).to_edge(UP, buff=0.4)
        sub = VGroup(
            Text("传字符串默认走 ", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
            Text("MathTex", font=MONO, font_size=16, color=TEAL, warn_missing_font=False),
            Text("；中文必须包成 ", font=CN, font_size=16,
                 color=GREY_B, warn_missing_font=False),
            Text("Text(..., font='STLiti')", font=MONO, font_size=16,
                 color=TEAL, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.06).next_to(title, DOWN, buff=0.18)
        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B, warn_missing_font=False),
            Text("LabeledDot('", font=MONO, font_size=15, color=RED,
                 warn_missing_font=False),
            Text("中文", font=CN, font_size=15, color=RED,
                 warn_missing_font=False),
            Text("')", font=MONO, font_size=15, color=RED,
                 warn_missing_font=False),
            Text(" 直接报错；radius=None 时按标签尺寸自动算", font=CN, font_size=15,
                 color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.4)

        labels = [
            (LabeledDot(Text("中文", font=CN, font_size=20,
                             warn_missing_font=False), color=TEAL), "Text"),
            (LabeledDot("a^2", color=BLUE), "MathTex"),
            (LabeledDot(Text("32", font=MONO, font_size=18,
                             warn_missing_font=False), color=GREEN), "Text"),
            (LabeledDot("V_i", color=ORANGE), "MathTex"),
        ]
        group = VGroup()
        caps = VGroup()
        for i, (d, tag) in enumerate(labels):
            d.move_to([(i - 1.5) * 3.0, 0.8, 0])
            cap = VGroup(
                Text("label = ", font=MONO, font_size=13, color=GREY_B,
                     warn_missing_font=False),
                Text(tag, font=MONO, font_size=13, color=YELLOW,
                     warn_missing_font=False),
            ).arrange(RIGHT, buff=0.02).next_to(d, DOWN, buff=0.6)
            group.add(d)
            caps.add(cap)

        self.play(FadeIn(title), FadeIn(sub), FadeIn(note), run_time=0.5)
        self.play(FadeIn(group, shift=UP * 0.3), FadeIn(caps), run_time=0.8)
        for d in group:
            self.play(d.animate.scale(1.2), run_time=0.3)
            self.play(d.animate.scale(1 / 1.2), run_time=0.3)
        self.wait(0.8)
