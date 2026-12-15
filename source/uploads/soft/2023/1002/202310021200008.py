from manim import *

CN = "STLiti"
MONO = "Consolas"


class DecimalFormat(Scene):
    """小数位与格式：num_decimal_places / include_sign / group_with_commas 实测。0.22.1 实测。"""

    def construct(self):
        header = VGroup(
            Text("显示格式：", font=CN, font_size=28, color=BLUE_B),
            Text("num_decimal_places", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        rows = [
            ("默认两位", "num_decimal_places=2",
             DecimalNumber(3.14159, num_decimal_places=2, font_size=36, color=TEAL)),
            ("保留四位", "num_decimal_places=4",
             DecimalNumber(3.14159, num_decimal_places=4, font_size=36, color=GOLD)),
            ("带正号", "include_sign=True",
             DecimalNumber(-1.5, num_decimal_places=3, include_sign=True, font_size=36, color=GOLD)),
            ("千分位", "group_with_commas=True",
             DecimalNumber(1234.5, num_decimal_places=1, group_with_commas=True, font_size=36, color=TEAL)),
        ]
        y = 2.5
        for zh, code, number in rows:
            lab = VGroup(
                Text(zh + "：", font=CN, font_size=19, color=BLUE_B),
                Text(code, font=MONO, font_size=15, color=GREY_B),
            ).arrange(RIGHT, buff=0.12).move_to(LEFT * 3.6 + UP * y)
            number.move_to(RIGHT * 3.4 + UP * y)
            self.play(FadeIn(lab), FadeIn(number), run_time=0.5)
            y -= 1.1

        # 滚动演示：set_value 改数值，小数位格式保持不变
        tr = ValueTracker(0)
        demo = DecimalNumber(0, num_decimal_places=3, font_size=38, color=YELLOW)
        demo.add_updater(lambda m: m.set_value(tr.get_value()))
        demo.move_to(RIGHT * 3.4 + DOWN * 2.5)
        cap = VGroup(
            Text("数值滚动", font=CN, font_size=17, color=GOLD),
        ).move_to(LEFT * 3.6 + DOWN * 2.5)
        self.play(FadeIn(demo), FadeIn(cap), run_time=0.5)
        self.play(tr.animate.set_value(2.71828), run_time=1.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("3.14159", font=MONO, font_size=14, color=YELLOW),
            Text(" → 2 位显示 ", font=CN, font_size=14, color=YELLOW),
            Text("3.14", font=MONO, font_size=14, color=YELLOW),
            Text("，4 位显示 ", font=CN, font_size=14, color=YELLOW),
            Text("3.1416", font=MONO, font_size=14, color=YELLOW),
            Text("（四舍五入）", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.5)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
