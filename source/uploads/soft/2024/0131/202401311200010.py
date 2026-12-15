# -*- coding: utf-8 -*-
"""035 场景2：line_spacing 行距与 arrange(DOWN) 自动排布。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class LineSpacingScene(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"
        title = VGroup(
            Text("行距与多行排版", font=CN, font_size=36, color=YELLOW),
            Text("line_spacing / arrange(DOWN)", font=MONO, font_size=18, color=WHITE),
        ).arrange(RIGHT, buff=0.5).to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.6)

        # 三种行距对比
        t05 = Text("第一行\n第二行\n第三行", font=CN, font_size=28,
                   line_spacing=0.5, color=TEAL)
        t10 = Text("第一行\n第二行\n第三行", font=CN, font_size=28,
                   line_spacing=1.0, color=YELLOW)
        t20 = Text("第一行\n第二行\n第三行", font=CN, font_size=28,
                   line_spacing=2.0, color=ORANGE)
        group = VGroup(t05, t10, t20).arrange(RIGHT, buff=0.7)
        group.shift(UP * 0.45)
        labels = VGroup(
            Text("0.5", font=MONO, font_size=18, color=TEAL),
            Text("1.0", font=MONO, font_size=18, color=YELLOW),
            Text("2.0", font=MONO, font_size=18, color=ORANGE),
        ).arrange(RIGHT, buff=2.45).next_to(group, DOWN, buff=0.35)
        for t in (t05, t10, t20):
            self.play(FadeIn(t), run_time=0.5)
        self.play(FadeIn(labels), run_time=0.4)

        # arrange(DOWN) 自动按包围盒排开
        a = Text("Hello Manim", font=MONO, font_size=32, color=WHITE)
        b = Text("纯文本排版", font=CN, font_size=32, color=YELLOW)
        c = Text("arrange(DOWN, buff=0.5)", font=MONO, font_size=20, color=BLUE)
        layout = VGroup(a, b).arrange(DOWN, buff=0.5).to_edge(DOWN, buff=1.1)
        c.next_to(layout, RIGHT, buff=0.6)
        self.play(FadeIn(a), FadeIn(b), run_time=0.6)
        self.play(FadeIn(c), run_time=0.4)
        self.wait(1.3)
