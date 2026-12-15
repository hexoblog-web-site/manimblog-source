# -*- coding: utf-8 -*-
"""034 场景2：rate_func 三种速率对比——平方根变慢 / 线性匀速 / 平方变快。"""
from manim import *

CN = "STLiti"      # 中文说明专用中文字体
MONO = "Consolas"  # 纯英文/代码等宽字体


class RateFuncCompare(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("rate_func 控制逐字节奏", font=CN, font_size=34, color=YELLOW, warn_missing_font=False),
            Text("t**0.5 / linear / t**2", font=MONO, font_size=18, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.5).to_edge(UP, buff=0.35)
        self.play(FadeIn(title), run_time=0.5)

        # 三行：中文标签(STLiti) + 速率表达式(Consolas) 混排
        specs = [
            ("慢速 · 先快后慢", "lambda t: t ** 0.5", "Slow speed for display text", BLUE),
            ("匀速 · 线性", "rate_func=linear", "Normal speed for display text", TEAL),
            ("快速 · 越来越快", "lambda t: t ** 2", "Fast speed for display text", GREEN),
        ]
        rows = VGroup()
        for lab, expr, content, col in specs:
            head = VGroup(
                Text(lab, font=CN, font_size=18, color=col, warn_missing_font=False),
                Text(expr, font=MONO, font_size=16, color=WHITE, warn_missing_font=False),
            ).arrange(RIGHT, buff=0.35)
            body = Text(content, font=MONO, font_size=26, color=col, warn_missing_font=False)
            rows.add(VGroup(head, body).arrange(DOWN, buff=0.12, aligned_edge=LEFT))
        rows.arrange(DOWN, buff=0.48, aligned_edge=LEFT)
        rows.to_edge(LEFT, buff=0.8).shift(DOWN * 0.15)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.25) for r in rows],
                              lag_ratio=0.25), run_time=1.0)

        # 依次用三种速率逐字显示
        for i, (lab, expr, content, col) in enumerate(specs):
            body = rows[i][1]
            if i == 0:
                rf = lambda t: t ** 0.5
            elif i == 1:
                rf = linear
            else:
                rf = lambda t: t ** 2
            self.play(AddTextLetterByLetter(body, time_per_char=0.055, rate_func=rf),
                      run_time=1.2)

        note = VGroup(
            Text("同一支 ", font=CN, font_size=17, color=GREY_B, warn_missing_font=False),
            Text("AddTextLetterByLetter", font=MONO, font_size=17, color=YELLOW, warn_missing_font=False),
            Text("，换 ", font=CN, font_size=17, color=GREY_B, warn_missing_font=False),
            Text("rate_func", font=MONO, font_size=17, color=YELLOW, warn_missing_font=False),
            Text(" 就换节奏", font=CN, font_size=17, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.08).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
