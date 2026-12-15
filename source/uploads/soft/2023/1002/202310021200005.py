from manim import *

CN = "STLiti"
MONO = "Consolas"


class DecimalBase(Scene):
    """DecimalNumber 基础：数字是可动画 Mobject，set_value 改值，Integer 只显示整数。0.22.1 实测。"""

    def construct(self):
        header = VGroup(
            Text("变量基础：", font=CN, font_size=28, color=BLUE_B),
            Text("DecimalNumber", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        # 中英混排：中文标签用 STLiti，公式符号交给 MathTex，数值用 DecimalNumber
        tracker = ValueTracker(0)
        lab = VGroup(
            Text("圆周率", font=CN, font_size=24, color=TEAL),
            MathTex(r"\pi", font_size=28, color=TEAL),
            MathTex("=", font_size=28, color=TEAL),
        ).arrange(RIGHT, buff=0.12).move_to(UP * 2.3)
        num = DecimalNumber(0, num_decimal_places=2, font_size=44, color=YELLOW)
        num.next_to(lab, RIGHT, buff=0.18)
        num.add_updater(lambda m: m.set_value(tracker.get_value()))
        self.play(FadeIn(lab), FadeIn(num), run_time=0.6)
        self.play(tracker.animate.set_value(3.14159), run_time=1.6)
        self.wait(0.4)

        cap = VGroup(
            Text("DecimalNumber 把数字变成可动画的 ", font=CN, font_size=18, color=GOLD),
            Text("Mobject", font=MONO, font_size=18, color=GOLD),
            Text("，set_value 一改，画面就跟着变", font=CN, font_size=18, color=GOLD),
        ).arrange(RIGHT, buff=0.06).move_to(UP * 0.9)
        self.play(FadeIn(cap), run_time=0.6)

        # Integer：num_decimal_places 固定 0，浮点值四舍五入成整数
        itr = ValueTracker(100.123)
        ilab = VGroup(
            Text("整数演示：", font=CN, font_size=22, color=BLUE_B),
            Text("n", font=MONO, font_size=22, color=BLUE_B),
            MathTex("=", font_size=24, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).move_to(DOWN * 0.5)
        inum = Integer(100.123, font_size=44, color=TEAL)
        inum.next_to(ilab, RIGHT, buff=0.18)
        inum.add_updater(lambda m: m.set_value(itr.get_value()))
        self.play(FadeIn(ilab), FadeIn(inum), run_time=0.6)
        self.play(itr.animate.set_value(248.6), run_time=1.6)
        self.wait(0.4)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("DecimalNumber", font=MONO, font_size=15, color=YELLOW),
            Text(" 默认保留 2 位，", font=CN, font_size=15, color=YELLOW),
            Text("Integer", font=MONO, font_size=15, color=YELLOW),
            Text(" 固定 0 位（四舍五入）", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.4)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
