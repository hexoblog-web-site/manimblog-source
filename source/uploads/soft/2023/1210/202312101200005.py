from manim import *

CN = "STLiti"
MONO = "Consolas"


class TextRich(Scene):
    """Text 富文本：t2c/t2w 局部样式 + 中英混排 VGroup.arrange(RIGHT)。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("文字家族：", font=CN, font_size=28, color=BLUE_B),
            Text("Text", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 中英混排：中文说明 + 代码名，各用各的字体
        mix = VGroup(
            Text("中文用 ", font=CN, font_size=23),
            Text("STLiti", font=MONO, font_size=21, color=TEAL),
            Text("，代码用 ", font=CN, font_size=23),
            Text("Consolas", font=MONO, font_size=21, color=GOLD),
        ).arrange(RIGHT, buff=0.08).move_to(UP * 2.2)
        self.play(Write(mix), run_time=1.0)

        # t2c：命中字符拆成独立 submobject 并单独上色（探针实测 ABC 的 A/B 各 1 个 submobject）
        cap1 = VGroup(
            Text("t2c", font=MONO, font_size=18, color=BLUE_B),
            Text(" 局部着色", font=CN, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.06).move_to(UP * 1.15)
        colored = Text("MANIM", font=MONO, font_size=44,
                       t2c={"M": RED_B, "A": YELLOW, "N": TEAL, "I": BLUE_B}).move_to(UP * 0.45)
        self.play(FadeIn(cap1), Write(colored), run_time=0.9)

        # t2w：局部字重
        cap2 = VGroup(
            Text("t2w", font=MONO, font_size=18, color=TEAL),
            Text(" 局部字重", font=CN, font_size=18, color=TEAL),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 0.5)
        weights = Text("BOLD", font=MONO, font_size=40,
                       t2w={"B": "BOLD", "O": "NORMAL", "L": "BOLD"}).move_to(DOWN * 1.2)
        self.play(FadeIn(cap2), Write(weights), run_time=0.9)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("t2c/t2w", font=MONO, font_size=15, color=YELLOW),
            Text(" 把命中字符拆成独立 submobject；中英同句用 ", font=CN, font_size=15, color=YELLOW),
            Text("VGroup.arrange(RIGHT)", font=MONO, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.85)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
