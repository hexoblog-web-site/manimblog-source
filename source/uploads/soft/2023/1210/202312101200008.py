from manim import *

CN = "STLiti"
MONO = "Consolas"


class ParagraphDemo(Scene):
    """Paragraph：多行段落排版，每行一个 submobject，line_spacing 控制行距。探针实测无 .lines 属性。"""

    def construct(self):
        title = VGroup(
            Text("段落排版：", font=CN, font_size=28, color=BLUE_B),
            Text("Paragraph", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 中文诗句段落：多行文本
        poem = Paragraph(
            "春晓", "春眠不觉晓", "处处闻啼鸟",
            "夜来风雨声", "花落知多少",
            font=CN, font_size=26, line_spacing=1.2,
        ).move_to(UP * 0.6)
        self.play(Write(poem), run_time=1.6)

        # 行距对比：紧凑 vs 宽松
        tight = Paragraph("第一行", "第二行", font=CN, font_size=18, line_spacing=0.8)
        loose = Paragraph("第一行", "第二行", font=CN, font_size=18, line_spacing=1.6)
        tg = VGroup(
            VGroup(
                Text("紧 ", font=CN, font_size=13, color=TEAL),
                Text("line_spacing=0.8", font=MONO, font_size=13, color=TEAL),
            ).arrange(RIGHT, buff=0.02),
            tight,
        ).arrange(DOWN, buff=0.15).move_to(DOWN * 1.75 + LEFT * 3.2)
        lg = VGroup(
            VGroup(
                Text("松 ", font=CN, font_size=13, color=GOLD),
                Text("line_spacing=1.6", font=MONO, font_size=13, color=GOLD),
            ).arrange(RIGHT, buff=0.02),
            loose,
        ).arrange(DOWN, buff=0.15).move_to(DOWN * 1.75 + RIGHT * 3.2)
        self.play(FadeIn(tg, shift=UP * 0.2), FadeIn(lg, shift=UP * 0.2), run_time=0.9)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=YELLOW),
            Text("Paragraph", font=MONO, font_size=15, color=YELLOW),
            Text(" 是 ", font=CN, font_size=15, color=YELLOW),
            Text("VGroup", font=MONO, font_size=15, color=YELLOW),
            Text("，每行一个 submobject，无 .lines 属性", font=CN, font_size=15, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 3.0)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
