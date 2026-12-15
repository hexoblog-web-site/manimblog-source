# -*- coding: utf-8 -*-
"""005-S1 小数位与补零：num_decimal_places 0/1/2/3/5 与 show_ellipsis。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class DecimalPlaces(Scene):
    """小数位与补零：num_decimal_places 控制位数，show_ellipsis 追加 \\dots。"""

    def construct(self):
        header = VGroup(
            Text("小数位与补零：", font=CN, font_size=28, color=BLUE_B),
            Text("num_decimal_places", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        rows = []
        for i, nd in enumerate((0, 1, 2, 3, 5)):
            label = Text("nd=%d" % nd, font=MONO, font_size=20, color=TEAL)
            val = DecimalNumber(3.1415926, num_decimal_places=nd, font_size=32)
            row = VGroup(label, val).arrange(RIGHT, buff=0.7)
            row.move_to(UP * (2.0 - i * 0.85))
            rows.append(row)
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.15), run_time=1.6)

        # 补零：同一数值按不同位数显示
        tag = VGroup(
            Text("补零实测：", font=CN, font_size=19, color=GOLD),
            Text("1 -> 1.000", font=MONO, font_size=19, color=GOLD),
        ).arrange(RIGHT, buff=0.15).move_to(DOWN * 2.5)
        self.play(FadeIn(tag), run_time=0.6)

        # show_ellipsis=True：0.22.1 实测无条件追加 \dots
        ell = VGroup(
            Text("show_ellipsis=True：", font=CN, font_size=17, color=YELLOW),
            Text("3.142\\dots", font=MONO, font_size=17, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).move_to(DOWN * 3.0)
        self.play(FadeIn(ell), run_time=0.6)
        self.wait(1.4)
