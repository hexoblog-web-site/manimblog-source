# -*- coding: utf-8 -*-
"""005-S2 格式化与千分位：include_sign / group_with_commas / unit / 背景。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class DecimalFormat(Scene):
    """格式化：0.22.1 无 formatting 参数，靠 include_sign / group_with_commas / unit 组合。"""

    def construct(self):
        header = VGroup(
            Text("格式化与千分位：", font=CN, font_size=28, color=BLUE_B),
            Text("include_sign / group_with_commas", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        # 正负号
        l1 = VGroup(
            Text("include_sign=True：", font=CN, font_size=19, color=TEAL),
            Text("+3.14 / -3.14 / +0.00", font=MONO, font_size=18, color=TEAL),
        ).arrange(RIGHT, buff=0.15).move_to(UP * 2.0)
        self.play(FadeIn(l1), run_time=0.6)

        # 千分位
        l2 = VGroup(
            Text("group_with_commas：", font=CN, font_size=19, color=GOLD),
            Text("1,234,568", font=MONO, font_size=18, color=GOLD),
            Text(" vs ", font=MONO, font_size=16, color=GOLD),
            Text("1234568", font=MONO, font_size=18, color=GOLD),
        ).arrange(RIGHT, buff=0.12).move_to(UP * 0.95)
        self.play(FadeIn(l2), run_time=0.6)

        # 单位
        l3 = VGroup(
            Text("单位：", font=CN, font_size=19, color=PURPLE_A),
            Text("unit", font=MONO, font_size=18, color=PURPLE_A),
        ).arrange(RIGHT, buff=0.12).move_to(UP * -0.1)
        speed = DecimalNumber(
            3.14, unit="(km/s)", unit_buff_per_font_unit=0.02,
            num_decimal_places=2,
        ).next_to(l3, RIGHT, buff=0.6)
        self.play(FadeIn(l3), FadeIn(speed), run_time=0.7)

        # 背景高亮
        l4 = VGroup(
            Text("背景高亮：", font=CN, font_size=19, color=RED_C),
            Text("include_background_rectangle=True", font=MONO, font_size=16, color=RED_C),
        ).arrange(RIGHT, buff=0.12).move_to(DOWN * 1.15)
        hi = DecimalNumber(
            99.5, include_background_rectangle=True, font_size=34,
        ).next_to(l4, RIGHT, buff=0.5)
        self.play(FadeIn(l4), FadeIn(hi), run_time=0.7)

        # 实测结论
        note = VGroup(
            Text("实测：0.22.1 无 ", font=CN, font_size=16, color=YELLOW),
            Text("formatting", font=MONO, font_size=16, color=YELLOW),
            Text(" 参数，内部 ", font=CN, font_size=16, color=YELLOW),
            Text("_get_formatter()", font=MONO, font_size=16, color=YELLOW),
            Text(" 拼出 ", font=CN, font_size=16, color=YELLOW),
            Text("{:+,.2f}", font=MONO, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.4)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.4)
