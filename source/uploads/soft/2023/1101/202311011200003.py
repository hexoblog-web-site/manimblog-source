from manim import *

CN = "STLiti"
MONO = "Consolas"


class FontAndSize(Scene):
    """0.22.1 实跑：font 精确匹配字体名；中文用 STLiti，英文用 Consolas；font_size 控制字号。"""

    def construct(self):
        title = VGroup(
            Text("字体与字号", font=CN, font_size=30, color=BLUE_B),
            Text("  font / font_size / warn_missing_font", font=MONO, font_size=17, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        rows = VGroup(
            VGroup(
                Text("中文 → ", font=CN, font_size=18, color=GREY_B).scale(0.95),
                Text("STLiti", font=MONO, font_size=18, color=TEAL),
                Text(" 纯文本怎么显示", font=CN, font_size=40, color=YELLOW),
            ).arrange(RIGHT, buff=0.14),
            VGroup(
                Text("英文 → ", font=CN, font_size=18, color=GREY_B).scale(0.95),
                Text("Consolas", font=MONO, font_size=18, color=TEAL),
                Text(" Hello Manim", font=MONO, font_size=40, color=GREEN),
            ).arrange(RIGHT, buff=0.14),
            VGroup(
                Text("字号 → ", font=CN, font_size=18, color=GREY_B).scale(0.95),
                Text("24", font=MONO, font_size=24, color=WHITE),
                Text(" / ", font=MONO, font_size=20, color=GREY_B),
                Text("40", font=MONO, font_size=40, color=WHITE),
                Text(" / ", font=MONO, font_size=20, color=GREY_B),
                Text("56", font=MONO, font_size=56, color=WHITE),
            ).arrange(RIGHT, buff=0.12),
        ).arrange(DOWN, buff=0.55).shift(UP * 0.25)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                              lag_ratio=0.18), run_time=1.5)

        note = VGroup(
            Text("实测：font_list() 共 ", font=CN, font_size=15, color=GRAY_B),
            Text("190", font=MONO, font_size=15, color=GRAY_B),
            Text(" 款字体；", font=CN, font_size=15, color=GRAY_B),
            Text("STLiti", font=MONO, font_size=15, color=GRAY_B),
            Text(" / ", font=MONO, font_size=15, color=GRAY_B),
            Text("Consolas", font=MONO, font_size=15, color=GRAY_B),
            Text(" 精确命中；字体名写错会回退系统默认并告警。", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.8)
