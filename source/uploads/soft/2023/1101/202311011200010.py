from manim import *

CN = "STLiti"
MONO = "Consolas"


class TextColors(Scene):
    """0.22.1 实跑：color 给整段 Text 上色，每个字符 fill 相同；gradient 传颜色元组做渐变。"""

    def construct(self):
        title = VGroup(
            Text("颜色", font=CN, font_size=30, color=BLUE_B),
            Text("  color / gradient", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        rows = VGroup(
            VGroup(
                Text("单色 ", font=CN, font_size=17, color=GREY_B),
                Text("color=RED", font=MONO, font_size=17, color=TEAL),
                Text(" → ", font=CN, font_size=17, color=GREY_B),
                Text("Hello Manim", font=MONO, font_size=38, color=RED),
            ).arrange(RIGHT, buff=0.08),
            VGroup(
                Text("单色 ", font=CN, font_size=17, color=GREY_B),
                Text("color=YELLOW", font=MONO, font_size=17, color=TEAL),
                Text(" → ", font=CN, font_size=17, color=GREY_B),
                Text("Hello Manim", font=MONO, font_size=38, color=YELLOW),
            ).arrange(RIGHT, buff=0.08),
            VGroup(
                Text("渐变 ", font=CN, font_size=17, color=GREY_B),
                Text("gradient=(RED,BLUE)", font=MONO, font_size=17, color=TEAL),
                Text(" → ", font=CN, font_size=17, color=GREY_B),
                Text("Hello Manim", font=MONO, font_size=38, gradient=(RED, BLUE)),
            ).arrange(RIGHT, buff=0.08),
            VGroup(
                Text("渐变 ", font=CN, font_size=17, color=GREY_B),
                Text("gradient=(BLUE,GREEN)", font=MONO, font_size=17, color=TEAL),
                Text(" → ", font=CN, font_size=17, color=GREY_B),
                Text("Hello Manim", font=MONO, font_size=38, gradient=(BLUE, GREEN)),
            ).arrange(RIGHT, buff=0.08),
        ).arrange(DOWN, buff=0.42).shift(UP * 0.25)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                              lag_ratio=0.15), run_time=1.8)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GRAY_B),
            Text("color", font=MONO, font_size=15, color=GRAY_B),
            Text(" 默认 ", font=CN, font_size=15, color=GRAY_B),
            Text("None", font=MONO, font_size=15, color=GRAY_B),
            Text("（白）；", font=CN, font_size=15, color=GRAY_B),
            Text("gradient", font=MONO, font_size=15, color=GRAY_B),
            Text(" 接收颜色元组，逐字均匀过渡。", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.8)
