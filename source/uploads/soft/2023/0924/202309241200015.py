# -*- coding: utf-8 -*-
"""005-S3 数值递增动画：ValueTracker + add_updater 驱动 DecimalNumber。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class DecimalIncrement(Scene):
    """数值递增：tracker.animate.set_value 驱动 updater，显示随帧刷新。"""

    def construct(self):
        header = VGroup(
            Text("数值递增动画：", font=CN, font_size=28, color=BLUE_B),
            Text("ValueTracker", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        tracker = ValueTracker(0.0)
        num = DecimalNumber(0, num_decimal_places=2, font_size=60, color=YELLOW)
        num.add_updater(lambda m: m.set_value(tracker.get_value()))
        num.move_to(UP * 1.1)
        self.play(FadeIn(num), run_time=0.5)

        # 直接 set_value：瞬间跳变，不经过动画
        tag1 = VGroup(
            Text("set_value：", font=CN, font_size=18, color=TEAL),
            Text("瞬间跳变", font=CN, font_size=18, color=TEAL),
        ).arrange(RIGHT, buff=0.12).move_to(UP * -0.05)
        self.play(FadeIn(tag1), run_time=0.4)
        tracker.set_value(3.14)
        num.update()
        self.wait(0.5)

        # 动画递增：tracker 作为动画对象
        tag2 = VGroup(
            Text("tracker.animate.set_value：", font=CN, font_size=17, color=GOLD),
            Text("逐帧刷新", font=CN, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.12).move_to(DOWN * 0.75)
        self.play(FadeIn(tag2), run_time=0.4)
        self.play(tracker.animate.set_value(12.75), run_time=2.0)
        self.play(tracker.animate.increment_value(2.25), run_time=1.0)

        # increment_value 直接递增
        tag3 = VGroup(
            Text("increment_value：", font=CN, font_size=17, color=PURPLE_A),
            Text("原地累加", font=CN, font_size=17, color=PURPLE_A),
        ).arrange(RIGHT, buff=0.12).move_to(DOWN * 1.6)
        self.play(FadeIn(tag3), run_time=0.4)
        tracker.set_value(tracker.get_value() + 5)
        num.update()
        self.wait(0.5)

        note = VGroup(
            Text("实测：", font=CN, font_size=16, color=YELLOW),
            Text("get_value()", font=MONO, font_size=16, color=YELLOW),
            Text(" 返回未舍入原值；显示位数只影响字符串。", font=CN, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.6)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)

        num.clear_updaters()
