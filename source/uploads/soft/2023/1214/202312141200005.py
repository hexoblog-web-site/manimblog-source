from manim import *

CN = "STLiti"
MONO = "Consolas"


class ColorBasic(Scene):
    """0.22.1 实跑：color 单色作用于整段 Text / MathTex，逐字 fill 同色。"""

    def construct(self):
        title = VGroup(
            Text("单色：color 参数", font=CN, font_size=32, color=BLUE_B),
            Text("color=RED / YELLOW / GREEN", font=MONO, font_size=16, color=BLUE_B),
        ).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.5)

        rows = VGroup(
            VGroup(
                Text("中文", font=CN, font_size=18, color=GREY_B).scale(0.9),
                Text("你好，世界", font=CN, font_size=40, color=YELLOW),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                Text("英文", font=CN, font_size=18, color=GREY_B).scale(0.9),
                Text("hello world", font=MONO, font_size=40, color=RED),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                Text("公式", font=CN, font_size=18, color=GREY_B).scale(0.9),
                MathTex(r"a^2 + b^2 = c^2", font_size=42, color=GREEN),
            ).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, buff=0.7).shift(UP * 0.15)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.25) for r in rows],
                              lag_ratio=0.2), run_time=1.4)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("color", font=MONO, font_size=15, color=YELLOW),
            Text(" 给整段上色，每个字符 fill 相同；", font=CN, font_size=15, color=YELLOW),
            Text("默认值是 ", font=CN, font_size=15, color=YELLOW),
            Text("None", font=MONO, font_size=15, color=YELLOW),
            Text("（白）。", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to([0, -2.85, 0])
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
