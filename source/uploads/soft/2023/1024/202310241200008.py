from manim import *
import os

# Tex 家族需要 LaTeX：前置 TinyTeX bin，否则渲染失败
os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class TexTextMode(Scene):
    """Tex 走 LaTeX 文本模式，MathTex 走数学模式；中文不能塞进 Tex。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("Tex 文本模式", font=CN, font_size=32, color=BLUE_B),
            Text("  vs  MathTex", font=MONO, font_size=22, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        tex = Tex("F = ma", font_size=56, color=TEAL)
        mt = MathTex("F = ma", font_size=56, color=YELLOW)
        tex.move_to(LEFT * 3.3 + UP * 0.6)
        mt.move_to(RIGHT * 3.3 + UP * 0.6)

        lab_tex = VGroup(
            Text("Tex", font=MONO, font_size=22, color=TEAL),
            Text("  文本模式", font=CN, font_size=18, color=GRAY_B),
        ).arrange(RIGHT, buff=0.08).next_to(tex, DOWN, buff=0.4)
        lab_mt = VGroup(
            Text("MathTex", font=MONO, font_size=22, color=YELLOW),
            Text("  数学模式", font=CN, font_size=18, color=GRAY_B),
        ).arrange(RIGHT, buff=0.08).next_to(mt, DOWN, buff=0.4)

        self.play(FadeIn(tex), FadeIn(lab_tex), run_time=0.6)
        self.play(FadeIn(mt), FadeIn(lab_mt), run_time=0.6)

        mid = VGroup(
            Text("空格原样保留", font=CN, font_size=17, color=WHITE),
            Text("  /  ", font=MONO, font_size=16, color=GRAY_B),
            Text("字形更贴近正文", font=CN, font_size=17, color=WHITE),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 1.5)
        self.play(FadeIn(mid), run_time=0.5)

        warn = VGroup(
            Text("注意：Tex 传中文会触发 ", font=CN, font_size=17, color=RED),
            Text("LaTeX Unicode", font=MONO, font_size=16, color=RED),
            Text(" 错；中文用 ", font=CN, font_size=17, color=RED),
            Text("Text(font=STLiti)", font=MONO, font_size=16, color=RED),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(warn), run_time=0.6)
        self.wait(2.0)
