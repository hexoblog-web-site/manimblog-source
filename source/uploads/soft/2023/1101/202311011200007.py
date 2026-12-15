from manim import *

CN = "STLiti"
MONO = "Consolas"


class TextStyles(Scene):
    """0.22.1 实跑：weight=BOLD / slant=ITALIC / line_spacing 多行，逐项对照。"""

    def construct(self):
        title = VGroup(
            Text("显示样式", font=CN, font_size=30, color=BLUE_B),
            Text("  weight / slant / line_spacing", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        bold = VGroup(
            Text("粗体 ", font=CN, font_size=17, color=GREY_B),
            Text("weight=BOLD", font=MONO, font_size=17, color=TEAL),
            Text(" → ", font=CN, font_size=17, color=GREY_B),
            Text("Hello Manim", font=MONO, font_size=38, weight=BOLD, color=YELLOW),
        ).arrange(RIGHT, buff=0.08).shift(UP * 1.45)

        italic = VGroup(
            Text("斜体 ", font=CN, font_size=17, color=GREY_B),
            Text("slant=ITALIC", font=MONO, font_size=17, color=TEAL),
            Text(" → ", font=CN, font_size=17, color=GREY_B),
            Text("Hello Manim", font=MONO, font_size=38, slant=ITALIC, color=GREEN),
        ).arrange(RIGHT, buff=0.08)

        multi = VGroup(
            Text("行距 ", font=CN, font_size=17, color=GREY_B),
            Text("line_spacing=2", font=MONO, font_size=17, color=TEAL),
            Text(" → ", font=CN, font_size=17, color=GREY_B),
            Text("第一行 Manim\n第二行 Manim", font=CN, font_size=28,
                 line_spacing=2, color=BLUE_B),
        ).arrange(RIGHT, buff=0.08).shift(DOWN * 1.35)

        self.play(FadeIn(bold, shift=RIGHT * 0.2), run_time=0.6)
        self.play(FadeIn(italic, shift=RIGHT * 0.2), run_time=0.6)
        self.play(FadeIn(multi, shift=RIGHT * 0.2), run_time=0.7)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GRAY_B),
            Text("line_spacing=2", font=MONO, font_size=15, color=GRAY_B),
            Text(" 时两行高度 0.391 → 1.611；只对多行生效，单行无效。", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.8)
