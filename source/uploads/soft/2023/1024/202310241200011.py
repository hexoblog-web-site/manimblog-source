from manim import *
import os

# Tex 家族需要 LaTeX：前置 TinyTeX bin，否则渲染失败
os.environ["PATH"] = r"D:\manim-tools\TinyTeX\TinyTeX\bin\windows" + os.pathsep + os.environ.get("PATH", "")

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class PartialColor(Scene):
    """局部着色：tex_to_color_map 把 keys 注入 substrings_to_isolate 并逐段 set_color。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("局部着色", font=CN, font_size=32, color=BLUE_B),
            Text("  tex_to_color_map", font=MONO, font_size=20, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        plain = MathTex("a + b = c", font_size=70)
        plain.move_to(UP * 1.0)
        self.play(FadeIn(plain), run_time=0.6)
        self.wait(0.3)

        colored = MathTex(
            "a + b = c", font_size=70,
            tex_to_color_map={"a": RED, "b": BLUE, "c": GREEN},
        ).move_to(plain.get_center())
        self.play(Transform(plain, colored), run_time=1.2)

        code = Text(
            r'tex_to_color_map={"a":RED, "b":BLUE, "c":GREEN}',
            font=MONO, font_size=20, color=TEAL,
        ).next_to(plain, DOWN, buff=0.5)
        self.play(FadeIn(code), run_time=0.5)

        note = VGroup(
            Text("keys 自动进 ", font=CN, font_size=17, color=GRAY_B),
            Text("substrings_to_isolate", font=MONO, font_size=16, color=GRAY_B),
            Text("；片段被隔离后单独着色", font=CN, font_size=17, color=GRAY_B),
        ).arrange(RIGHT, buff=0.05).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.0)
