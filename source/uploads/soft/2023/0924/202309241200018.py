# -*- coding: utf-8 -*-
"""005-S4 综合应用：速度表盘，组合小数位、正负号、千分位、单位与联动。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class DecimalDashboard(Scene):
    """综合应用：DecimalNumber + ValueTracker + 参数组合做一个动态读数面板。"""

    def construct(self):
        header = VGroup(
            Text("综合应用：", font=CN, font_size=28, color=BLUE_B),
            Text("DecimalNumber", font=MONO, font_size=22, color=BLUE_B),
            Text(" 动态读数面板", font=CN, font_size=28, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        tracker = ValueTracker(0.0)
        # 主读数：两位小数 + 千分位 + 单位 + 正负号
        speed = DecimalNumber(
            0, num_decimal_places=2, group_with_commas=True,
            include_sign=True, unit="(km/s)", font_size=50, color=YELLOW,
        )
        speed.add_updater(lambda m: m.set_value(tracker.get_value()))
        speed.move_to(UP * 1.25)
        self.play(FadeIn(speed), run_time=0.5)

        # 进度条
        bar = Rectangle(width=9.0, height=0.28, color=BLUE_B).move_to(UP * 0.35)
        fill = Rectangle(width=0.02, height=0.28, fill_color=TEAL,
                         fill_opacity=0.9, stroke_width=0).move_to(bar.get_left() + RIGHT * 0.01)
        fill.add_updater(lambda m: m.become(
            Rectangle(
                width=max(0.02, 9.0 * tracker.get_value() / 2048.0),
                height=0.28, fill_color=TEAL, fill_opacity=0.9, stroke_width=0,
            ).move_to(bar.get_left() + RIGHT * max(0.02, 9.0 * tracker.get_value() / 2048.0) / 2)
        ))
        self.play(FadeIn(bar), FadeIn(fill), run_time=0.5)

        # 参数说明
        spec = VGroup(
            Text("num_decimal_places=2", font=MONO, font_size=16, color=TEAL),
            Text("group_with_commas=True", font=MONO, font_size=16, color=TEAL),
            Text("include_sign=True", font=MONO, font_size=16, color=TEAL),
            Text("unit=\"(km/s)\"", font=MONO, font_size=16, color=TEAL),
        ).arrange(RIGHT, buff=0.35).move_to(DOWN * 0.55)
        self.play(FadeIn(spec), run_time=0.5)

        # 动画：0 -> 2048.5
        self.play(tracker.animate.set_value(2048.5), run_time=3.0)
        self.wait(0.8)

        note = VGroup(
            Text("读数随 ", font=CN, font_size=17, color=GOLD),
            Text("ValueTracker", font=MONO, font_size=17, color=GOLD),
            Text(" 逐帧刷新，", font=CN, font_size=17, color=GOLD),
            Text("get_value()", font=MONO, font_size=17, color=GOLD),
            Text(" 始终保留完整精度。", font=CN, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 1.7)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.2)

        fill.clear_updaters()
        speed.clear_updaters()
