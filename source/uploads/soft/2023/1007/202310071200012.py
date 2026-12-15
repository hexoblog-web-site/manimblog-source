from manim import *

CN = "STLiti"
MONO = "Consolas"


class ChineseTitle(Scene):
    """中文标题：Title(中文) 触发 LaTeX Unicode 错；用 Text(STLiti)+Line 自搭。0.22.1 实测。"""

    def construct(self):
        header = VGroup(
            Text("中文标题：", font=CN, font_size=28, color=BLUE_B),
            Text("Text", font=MONO, font_size=22, color=BLUE_B),
            Text(" 自搭", font=CN, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(header), run_time=0.5)

        # 警示：Title 传中文会抛 LaTeX Unicode 错（不在脚本里实际构造，避免渲染失败）
        warn = VGroup(
            Text("Title(中文) 会报 ", font=CN, font_size=20, color=RED_B),
            Text("Unicode 错", font=MONO, font_size=20, color=RED_B),
        ).arrange(RIGHT, buff=0.08).move_to(UP * 2.3)
        self.play(FadeIn(warn), run_time=0.6)

        # 自搭中文标题：中文用 STLiti，英文用 Consolas，VGroup.arrange(RIGHT)
        zh = VGroup(
            Text("标题怎么添加", font=CN, font_size=38, color=BLUE_B),
            Text("Title", font=MONO, font_size=22, color=TEAL),
        ).arrange(RIGHT, buff=0.2).move_to(UP * 1.25)
        ul = Line(LEFT, RIGHT, color=BLUE_B, stroke_width=3).set_width(zh.width).next_to(zh, DOWN, buff=0.14)
        self.play(Write(zh), Create(ul), run_time=1.0)

        # 中文 + 公式混排标题：MathTex 只放公式，中文交给 Text
        mix = VGroup(
            Text("公式标题：", font=CN, font_size=22, color=GOLD),
            MathTex(r"$a^2 + b^2 = c^2$", font_size=26),
        ).arrange(RIGHT, buff=0.15).move_to(DOWN * 0.5)
        self.play(FadeIn(mix), run_time=0.8)

        # 英文标题仍可用原生 Title
        en = Title("English Title", font_size=26).move_to(DOWN * 1.7)
        self.play(FadeIn(en), run_time=0.7)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("Title(中文)", font=MONO, font_size=14, color=YELLOW),
            Text(" 抛 Unicode 错；中文标题用 ", font=CN, font_size=14, color=YELLOW),
            Text("Text(STLiti)+Line", font=MONO, font_size=14, color=YELLOW),
            Text(" 自搭，中英同句 ", font=CN, font_size=14, color=YELLOW),
            Text("VGroup.arrange(RIGHT)", font=MONO, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.1)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.0)
