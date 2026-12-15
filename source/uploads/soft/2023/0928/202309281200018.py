from manim import *

CN = "STLiti"
MONO = "Consolas"


class IntegerDashboard(Scene):
    """综合应用：大数字 + 千分位 + 正负号 + 单位 + 递增，组成整数统计面板。"""

    def construct(self):
        title = VGroup(
            Text("综合应用：整数统计面板", font=CN, font_size=29, color=BLUE_B),
            Text("  Integer Dashboard", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        big = Integer(0).scale(4.2).set_color(BLUE).shift(UP * 0.8)
        sub = VGroup(
            Text("累计访问：", font=CN, font_size=18, color=GRAY_B),
            Text("Integer", font=MONO, font_size=18, color=GRAY_B),
        ).arrange(RIGHT, buff=0.06).next_to(big, UP, buff=0.4)
        self.play(FadeIn(sub), FadeIn(big), run_time=0.7)
        for v in (128, 4096, 12345):
            self.play(big.animate.set_value(v), run_time=0.65)

        info = VGroup(
            VGroup(
                Text("同比 ", font=CN, font_size=16, color=GRAY_B),
                Integer(12, include_sign=True).scale(1.1).set_color(GREEN),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                Text("总量 ", font=CN, font_size=16, color=GRAY_B),
                Integer(1234567).scale(1.1).set_color(YELLOW),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                Text("耗时 ", font=CN, font_size=16, color=GRAY_B),
                Integer(42, unit="km").scale(1.1).set_color(RED_C),
            ).arrange(RIGHT, buff=0.1),
        ).arrange(RIGHT, buff=0.7).to_edge(DOWN, buff=0.85)
        self.play(FadeIn(info), run_time=0.8)

        note = VGroup(
            Text("显示取整、取值取整、格式化参数一次用齐；", font=CN, font_size=14, color=GRAY_B),
            Text("0.22.1", font=MONO, font_size=14, color=GRAY_B),
            Text(" 实跑通过", font=CN, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.2)
