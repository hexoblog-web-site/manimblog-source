from manim import *

CN = "STLiti"
MONO = "Consolas"


class Environments(Scene):
    """0.22.1 实跑：tex_environment 的可用写法与踩坑。"""

    def construct(self):
        title = VGroup(
            Text("tex_environment：多行与对齐", font=CN, font_size=34, color=BLUE_B),
            Text("  align* / aligned / flushleft", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.2).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)

        # (1) align*：MathTex 默认环境，用 \\ 换行、& 对齐
        a = MathTex(r"a &= b + c \\", r"d &= e - f",
                    tex_environment="align*", font_size=40)
        la = VGroup(
            Text("(1) align*（默认）", font=CN, font_size=17, color=TEAL),
            VGroup(
                Text("  \\\\", font=MONO, font_size=16, color=GREY_B),
                Text(" 换行，", font=CN, font_size=16, color=GREY_B),
                Text("&", font=MONO, font_size=16, color=GREY_B),
                Text(" 对齐", font=CN, font_size=16, color=GREY_B),
            ).arrange(RIGHT, buff=0.02),
        ).arrange(RIGHT, buff=0.1)
        ba = VGroup(a, la).arrange(DOWN, buff=0.3).move_to(UP * 2.0)
        self.play(Write(a), run_time=0.9)
        self.play(FadeIn(la), run_time=0.4)
        self.wait(0.3)

        # (2) aligned 要内嵌进公式文本，单独当 tex_environment 会报错
        b = MathTex(r"\begin{aligned} a &= b \\ c &= d \end{aligned}", font_size=40)
        lb = VGroup(
            Text("(2) aligned 内嵌", font=CN, font_size=17, color=BLUE),
            Text("  \\begin{aligned}...\\end{aligned}", font=MONO, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.1)
        bb = VGroup(b, lb).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(Write(b), run_time=0.9)
        self.play(FadeIn(lb), run_time=0.4)
        self.wait(0.3)

        # (3) Tex 文本模式：flushleft 环境
        c = Tex("Hello", "World", tex_environment="flushleft", font_size=40)
        lc = VGroup(
            Text("(3) Tex + flushleft", font=CN, font_size=17, color=GOLD),
            VGroup(
                Text("  文本模式，公式要自带 ", font=CN, font_size=15, color=GREY_B),
                Text("$...$", font=MONO, font_size=15, color=GREY_B),
            ).arrange(RIGHT, buff=0.02),
        ).arrange(RIGHT, buff=0.1)
        bc = VGroup(c, lc).arrange(DOWN, buff=0.3).move_to(DOWN * 2.0)
        self.play(Write(c), run_time=0.9)
        self.play(FadeIn(lc), run_time=0.4)

        warn = Text("踩坑：tex_environment=\"aligned\" 单独用会报 amsmath 错误",
                    font=CN, font_size=16, color=MAROON).move_to(DOWN * 3.4)
        self.play(FadeIn(warn), run_time=0.5)
        self.wait(1.5)
