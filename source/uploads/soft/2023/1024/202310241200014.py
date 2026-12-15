from manim import *
import os

# Tex 家族需要 LaTeX：前置 TinyTeX bin，否则渲染失败
os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class FontSizeScale(Scene):
    """font_size 是构造期字号；scale 是构造后几何缩放；两者可得到相同尺寸。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("font_size 与缩放", font=CN, font_size=32, color=BLUE_B),
            Text("  ·  height", font=MONO, font_size=20, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        a = MathTex("x^2", font_size=30, color=WHITE)
        b = MathTex("x^2", font_size=60, color=YELLOW)
        c = MathTex("x^2", font_size=30, color=BLUE).scale(2)
        a.move_to(LEFT * 4.2 + UP * 0.5)
        b.move_to(UP * 0.5)
        c.move_to(RIGHT * 4.2 + UP * 0.5)

        la = VGroup(
            Text("font_size=30", font=MONO, font_size=17, color=GRAY_B),
        ).next_to(a, DOWN, buff=0.45)
        lb = VGroup(
            Text("font_size=60", font=MONO, font_size=17, color=GRAY_B),
        ).next_to(b, DOWN, buff=0.45)
        lc = VGroup(
            Text("font_size=30", font=MONO, font_size=17, color=GRAY_B),
            Text(" + scale(2)", font=MONO, font_size=17, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).next_to(c, DOWN, buff=0.45)

        self.play(FadeIn(a), FadeIn(la), run_time=0.5)
        self.play(FadeIn(b), FadeIn(lb), run_time=0.5)
        self.play(FadeIn(c), FadeIn(lc), run_time=0.5)

        eq = VGroup(
            Text("后两者尺寸相同：", font=CN, font_size=18, color=WHITE),
            Text("scale", font=MONO, font_size=18, color=BLUE),
            Text(" 在渲染后做几何缩放", font=CN, font_size=18, color=WHITE),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 1.6)
        self.play(FadeIn(eq), run_time=0.5)

        note = Text("height 则缩放整条公式占据的高度", font=CN, font_size=17, color=YELLOW)
        note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)
