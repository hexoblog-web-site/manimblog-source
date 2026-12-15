from manim import *
import os

# Tex 家族需要 LaTeX：前置 TinyTeX bin，否则渲染失败
os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class MathTextMix(Scene):
    """中英公式混排：中文 Text(STLiti) + 公式 MathTex 拆 VGroup.arrange(RIGHT)；多段对齐。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("中英公式混排", font=CN, font_size=32, color=BLUE_B),
            Text("  VGroup", font=MONO, font_size=20, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        # 中文与公式拆开，各自用对的字体
        mix = VGroup(
            Text("公式：", font=CN, font_size=30, color=WHITE),
            MathTex("E = mc^2", font_size=42, color=YELLOW),
        ).arrange(RIGHT, buff=0.18).move_to(UP * 1.3)
        self.play(FadeIn(mix), run_time=0.7)

        # 多段公式左对齐
        parts = VGroup(
            MathTex("a = b", font_size=34),
            MathTex("c = d", font_size=34),
            MathTex("e = f", font_size=34),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(DOWN * 0.7)
        self.play(FadeIn(parts, shift=UP * 0.1), run_time=0.7)

        note = VGroup(
            Text("中文走 ", font=CN, font_size=17, color=GRAY_B),
            Text("Text", font=MONO, font_size=17, color=TEAL),
            Text("，公式走 ", font=CN, font_size=17, color=GRAY_B),
            Text("MathTex", font=MONO, font_size=17, color=TEAL),
            Text("，再 ", font=CN, font_size=17, color=GRAY_B),
            Text("arrange(RIGHT)", font=MONO, font_size=16, color=TEAL),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.0)
