# -*- coding: utf-8 -*-
"""044 场景0：五档画质 -q l/m/h/p/k 与 config 尺寸/帧率实测。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class QualityPresets(Scene):
    """五档质量：0.22.1 的 QUALITIES 实测，config.pixel_width/height/frame_rate。"""

    def construct(self):
        title = VGroup(
            Text("五档画质", font=CN, font_size=30, color=BLUE_B),
            Text("  -q l / m / h / p / k", font=MONO, font_size=20, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        rows = [
            ("-ql", "854 x 480", "15 fps", "低画质，快速预览", YELLOW),
            ("-qm", "1280 x 720", "30 fps", "中画质", TEAL),
            ("-qh", "1920 x 1080", "60 fps", "默认，成片用", BLUE_B),
            ("-qp", "2560 x 1440", "60 fps", "2K 制作级", PURPLE),
            ("-qk", "3840 x 2160", "60 fps", "4K 超高清", RED_B),
        ]
        cards = VGroup()
        for flag, res, fps, note, col in rows:
            card = VGroup(
                Text(flag, font=MONO, font_size=18, color=col),
                Text(res, font=MONO, font_size=17, color=WHITE),
                Text(fps, font=MONO, font_size=17, color=col),
                Text(note, font=CN, font_size=15, color=GREY_A),
            ).arrange(RIGHT, buff=0.0)
            # 用等宽手动列定位
            card[0].move_to(LEFT * 5.6)
            card[1].move_to(LEFT * 3.4)
            card[2].move_to(LEFT * 0.9)
            card[3].move_to(RIGHT * 2.0)
            bg = SurroundingRectangle(card, color=col, buff=0.16,
                                      corner_radius=0.08, stroke_width=1.5)
            cards.add(VGroup(bg, card))
        cards.arrange(DOWN, buff=0.12).shift(DOWN * 0.15)
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in cards],
                              lag_ratio=0.12), run_time=1.4)

        note = VGroup(
            Text("实测 config 默认：", font=CN, font_size=15, color=GREY_A),
            Text("pixel_width=1920, pixel_height=1080, frame_rate=60.0",
                 font=MONO, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.05)
        note2 = VGroup(
            Text("所以默认 ", font=CN, font_size=15, color=GREY_A),
            Text("quality='high_quality'", font=MONO, font_size=14, color=BLUE_B),
            Text("，等价于 -qh", font=CN, font_size=15, color=GREY_A),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.45)
        self.play(FadeIn(note), FadeIn(note2), run_time=0.6)
        self.wait(2.2)
