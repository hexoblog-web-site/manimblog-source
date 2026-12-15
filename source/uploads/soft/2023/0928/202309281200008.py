from manim import *

CN = "STLiti"
MONO = "Consolas"


class IntegerMode(Scene):
    """整数模式 num_decimal_places=0：Integer 与 DecimalNumber 显示相同，但 get_value 一个取整一个保留浮点。"""

    def construct(self):
        title = VGroup(
            Text("整数模式：num_decimal_places = 0", font=CN, font_size=27, color=BLUE_B),
            Text("  Integer vs DecimalNumber", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        left = VGroup(
            Text("Integer(10.56)", font=MONO, font_size=18, color=YELLOW),
            Integer(10.56).scale(2.6).set_color(YELLOW),
            Text("get_value() = 11", font=MONO, font_size=16, color=YELLOW),
        ).arrange(DOWN, buff=0.3).shift(LEFT * 3.2 + UP * 0.2)
        right = VGroup(
            Text("DecimalNumber(10.56, 0)", font=MONO, font_size=18, color=TEAL),
            DecimalNumber(10.56, num_decimal_places=0).scale(2.6).set_color(TEAL),
            Text("get_value() = 10.56", font=MONO, font_size=16, color=TEAL),
        ).arrange(DOWN, buff=0.3).shift(RIGHT * 3.2 + UP * 0.2)

        self.play(FadeIn(left), FadeIn(right), run_time=0.9)
        self.wait(0.5)

        eq = VGroup(
            Text("显示都是 ", font=CN, font_size=16, color=GRAY_B),
            Text("11", font=MONO, font_size=16, color=GRAY_B),
            Text("，但取值不同：", font=CN, font_size=16, color=GRAY_B),
            Text("Integer", font=MONO, font_size=16, color=YELLOW),
            Text(" 返回整数", font=CN, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(eq), run_time=0.6)
        self.wait(1.6)
