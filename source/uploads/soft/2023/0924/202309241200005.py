# -*- coding: utf-8 -*-
"""005-S0 DecimalNumber 基础：默认两位、自动补零、get_value 保留原值。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class DecimalBase(Scene):
    """DecimalNumber 基础：默认 num_decimal_places=2，get_value 返回未舍入原值。"""

    def construct(self):
        header = VGroup(
            Text("小数显示基础：", font=CN, font_size=28, color=BLUE_B),
            Text("DecimalNumber", font=MONO, font_size=24, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        # 默认两位小数（num_decimal_places=2）
        row1 = VGroup(
            Text("默认值：", font=CN, font_size=22, color=YELLOW),
            Text("num_decimal_places=2", font=MONO, font_size=18, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).move_to(UP * 1.75)
        num1 = DecimalNumber(3.1415926).next_to(row1, RIGHT, buff=0.5)
        self.play(FadeIn(row1), FadeIn(num1), run_time=0.7)

        # 负号自动显示，正号默认不显示
        row2 = VGroup(
            Text("负数自带符号：", font=CN, font_size=22, color=TEAL),
            Text("-3.14", font=MONO, font_size=18, color=TEAL),
        ).arrange(RIGHT, buff=0.12).move_to(UP * 0.45)
        num2 = DecimalNumber(-3.14).next_to(row2, RIGHT, buff=0.5)
        self.play(FadeIn(row2), FadeIn(num2), run_time=0.7)

        # 补零：不足位数自动补 0
        row3 = VGroup(
            Text("位数不足自动补零：", font=CN, font_size=22, color=GOLD),
            Text("num_decimal_places=3", font=MONO, font_size=18, color=GOLD),
        ).arrange(RIGHT, buff=0.12).move_to(DOWN * 0.85)
        num3 = DecimalNumber(1.5, num_decimal_places=3).next_to(row3, RIGHT, buff=0.5)
        self.play(FadeIn(row3), FadeIn(num3), run_time=0.7)

        # get_value 保留原始精度，不受显示舍入影响
        note = VGroup(
            Text("实测 ", font=CN, font_size=17, color=YELLOW),
            Text("get_value()=3.1415926", font=MONO, font_size=17, color=YELLOW),
            Text("，显示 ", font=CN, font_size=17, color=YELLOW),
            Text("3.14", font=MONO, font_size=17, color=YELLOW),
            Text(" 只是格式化结果", font=CN, font_size=17, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.15)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.5)
