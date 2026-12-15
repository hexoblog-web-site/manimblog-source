from manim import *

CN = "STLiti"
MONO = "Consolas"


class DisplayStyle(Scene):
    """0.22.1 实跑：\\displaystyle 只在行内公式里把字号抬起来。"""

    def construct(self):
        title = VGroup(
            Text("\\displaystyle 的作用范围", font=CN, font_size=34, color=BLUE_B),
            VGroup(
                Text("  Tex ", font=MONO, font_size=18, color=BLUE_B),
                Text("行内", font=CN, font_size=18, color=BLUE_B),
                Text(" vs MathTex align*", font=MONO, font_size=18, color=BLUE_B),
            ).arrange(RIGHT, buff=0.02),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        inline = Tex(r"$\sum_{n=1}^{N} n$", font_size=48)
        disp = Tex(r"$\displaystyle \sum_{n=1}^{N} n$", font_size=48)
        inline.move_to(LEFT * 3.5 + UP * 0.8)
        disp.move_to(RIGHT * 3.5 + UP * 0.8)

        lin_lab = VGroup(
            Text("行内：$...$", font=CN, font_size=18, color=TEAL),
            VGroup(
                Text("  实测 ", font=CN, font_size=16, color=GREY_B),
                Text("height = 0.642", font=MONO, font_size=16, color=GREY_B),
            ).arrange(RIGHT, buff=0.02),
        ).arrange(RIGHT, buff=0.1).next_to(inline, DOWN, buff=0.5)
        disp_lab = VGroup(
            Text("加 \\displaystyle", font=CN, font_size=18, color=BLUE),
            VGroup(
                Text("  实测 ", font=CN, font_size=16, color=GREY_B),
                Text("height = 1.446", font=MONO, font_size=16, color=GREY_B),
            ).arrange(RIGHT, buff=0.02),
        ).arrange(RIGHT, buff=0.1).next_to(disp, DOWN, buff=0.5)

        self.play(Write(inline), FadeIn(lin_lab), run_time=0.8)
        self.wait(0.4)
        self.play(Write(disp), FadeIn(disp_lab), run_time=0.9)
        self.wait(0.5)

        mid = VGroup(
            Text("MathTex 默认 align* 已是行间公式：", font=CN, font_size=18, color=GREY_B),
            Text("加不加 \\displaystyle 高度相同", font=CN, font_size=18, color=MAROON),
        ).arrange(RIGHT, buff=0.1).move_to(DOWN * 2.5)
        self.play(FadeIn(mid), run_time=0.5)

        rule = Text("行内公式想放大，用 \\displaystyle；行间公式本来就是展示样式。",
                    font=CN, font_size=17, color=GOLD).move_to(DOWN * 3.3)
        self.play(FadeIn(rule), run_time=0.5)
        self.wait(1.5)
