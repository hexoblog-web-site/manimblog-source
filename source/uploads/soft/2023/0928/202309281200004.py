from manim import *

CN = "STLiti"
MONO = "Consolas"


class IntegerBasics(Scene):
    """Integer 基础：传入浮点数，num_decimal_places 默认 0，get_value() 返回 np.round 后的整数。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("Integer 整数显示", font=CN, font_size=30, color=BLUE_B),
            Text("  Integer(10.56) -> 11", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        a = Integer(10.56).scale(2.2).set_color(YELLOW).shift(UP * 0.55 + LEFT * 2.6)
        a_cap = VGroup(
            Text("传入 ", font=CN, font_size=16, color=GRAY_B),
            Text("10.56", font=MONO, font_size=16, color=GRAY_B),
            Text("，显示 ", font=CN, font_size=16, color=GRAY_B),
            Text("11", font=MONO, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).next_to(a, DOWN, buff=0.3)
        b = Integer(-3.4).scale(2.2).set_color(TEAL).shift(UP * 0.55 + RIGHT * 2.6)
        b_cap = VGroup(
            Text("传入 ", font=CN, font_size=16, color=GRAY_B),
            Text("-3.4", font=MONO, font_size=16, color=GRAY_B),
            Text("，显示 ", font=CN, font_size=16, color=GRAY_B),
            Text("-3", font=MONO, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).next_to(b, DOWN, buff=0.3)

        self.play(FadeIn(a), FadeIn(a_cap), run_time=0.8)
        self.play(FadeIn(b), FadeIn(b_cap), run_time=0.8)

        note = VGroup(
            Text("get_value() = ", font=CN, font_size=15, color=GRAY_B),
            Text("int(np.round(x))", font=MONO, font_size=15, color=GRAY_B),
            Text("；2.5 -> 2（银行家舍入）", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.5)
