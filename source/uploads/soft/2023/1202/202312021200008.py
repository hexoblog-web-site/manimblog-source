from manim import *

CN = "STLiti"
MONO = "Consolas"


class MatrixDecimal(Scene):
    """DecimalMatrix：元素是 DecimalNumber，num_decimal_places 统一小数位。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("小数对齐：", font=CN, font_size=28, color=BLUE),
            Text("DecimalMatrix", font=MONO, font_size=22, color=BLUE),
        ).arrange(RIGHT, buff=0.15).to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.5)

        sub = VGroup(
            Text("元素类型 ", font=CN, font_size=17),
            Text("DecimalNumber", font=MONO, font_size=17, color=TEAL),
            Text("，按小数点对齐", font=CN, font_size=17),
        ).arrange(RIGHT, buff=0.05).next_to(title, DOWN, buff=0.2)
        self.play(FadeIn(sub), run_time=0.4)

        data = [[1.2, 3.45], [6.78, 9.0]]
        left = Matrix(data).shift(LEFT * 3.3)
        right = DecimalMatrix(
            data, element_to_mobject_config={"num_decimal_places": 2}
        ).shift(RIGHT * 3.3)
        self.play(FadeIn(left), FadeIn(right), run_time=0.9)

        lcap = VGroup(
            Text("Matrix", font=MONO, font_size=15, color=YELLOW),
            Text("：元素列宽不一", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).next_to(left, DOWN, buff=0.5)
        rcap = VGroup(
            Text("DecimalMatrix", font=MONO, font_size=15, color=GREEN),
            Text("：小数点对齐", font=CN, font_size=15, color=GREEN),
        ).arrange(RIGHT, buff=0.04).next_to(right, DOWN, buff=0.5)
        self.play(FadeIn(lcap), FadeIn(rcap), run_time=0.4)

        arrow = Arrow(LEFT * 1.6, RIGHT * 1.6, buff=0.2, color=GOLD).shift(DOWN * 0.1)
        self.play(GrowArrow(arrow), run_time=0.5)

        note = VGroup(
            Text("实测：传入 ", font=CN, font_size=16, color=GOLD),
            Text("num_decimal_places=2", font=MONO, font_size=16, color=GOLD),
            Text(" 统一保留两位，列宽一致", font=CN, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.5)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.2)
