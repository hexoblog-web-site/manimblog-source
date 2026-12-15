from manim import *
import os

# Tex 家族需要 LaTeX：前置 TinyTeX bin，否则 MathTex 渲染失败
os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class MathTexBasics(Scene):
    """单行 MathTex：从 LaTeX 字符串到公式，get_tex_string 反向取回原串。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("MathTex 单行公式", font=CN, font_size=32, color=BLUE_B),
            Text("  ·  0.22.1", font=MONO, font_size=20, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        formula = MathTex("z = \\sqrt{x^2+y^2}", font_size=64, color=YELLOW)
        formula.move_to(UP * 0.9)
        self.play(FadeIn(formula, shift=DOWN * 0.2), run_time=0.7)

        code = Text(r'MathTex("z = \sqrt{x^2+y^2}")',
                    font=MONO, font_size=24, color=TEAL)
        code.next_to(formula, DOWN, buff=0.45)
        self.play(FadeIn(code), run_time=0.5)

        ret = VGroup(
            Text("get_tex_string()  →  ", font=MONO, font_size=20, color=GRAY_B),
            Text(r"z = \sqrt{x^2+y^2}", font=MONO, font_size=20, color=GREEN),
        ).arrange(RIGHT, buff=0.08).next_to(code, DOWN, buff=0.45)
        self.play(FadeIn(ret), run_time=0.5)

        note = VGroup(
            Text("一个字符串 = ", font=CN, font_size=17, color=WHITE),
            Text("1", font=MONO, font_size=17, color=ORANGE),
            Text(" 个公式对象；特殊符号由 ", font=CN, font_size=17, color=WHITE),
            Text("LaTeX", font=MONO, font_size=17, color=ORANGE),
            Text(" 渲染", font=CN, font_size=17, color=WHITE),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.0)
