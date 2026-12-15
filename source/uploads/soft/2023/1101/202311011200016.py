from manim import *

CN = "STLiti"
MONO = "Consolas"


class TextMixed(Scene):
    """0.22.1 实跑：中英混排拆 VGroup(...).arrange(RIGHT)；stroke_width / height / width 三参数。"""

    def construct(self):
        title = VGroup(
            Text("中英混排与其余参数", font=CN, font_size=30, color=BLUE_B),
            Text("  VGroup.arrange(RIGHT) / stroke_width / height / width", font=MONO, font_size=15, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)

        sentence = VGroup(
            Text("中文用 ", font=CN, font_size=34, color=WHITE),
            Text("STLiti", font=MONO, font_size=34, color=BLUE_B),
            Text("，英文用 ", font=CN, font_size=34, color=WHITE),
            Text("Consolas", font=MONO, font_size=34, color=GOLD_B),
            Text("，各归其位。", font=CN, font_size=34, color=WHITE),
        ).arrange(RIGHT, buff=0.12).shift(UP * 1.5)
        self.play(FadeIn(sentence), run_time=0.8)

        rows = VGroup(
            VGroup(
                Text("描边 ", font=CN, font_size=17, color=GREY_B),
                Text("stroke_width=2", font=MONO, font_size=17, color=TEAL),
                Text(" → ", font=CN, font_size=17, color=GREY_B),
                Text("Hello", font=MONO, font_size=34, stroke_width=2, color=YELLOW),
            ).arrange(RIGHT, buff=0.08),
            VGroup(
                Text("定高 ", font=CN, font_size=17, color=GREY_B),
                Text("height=0.6", font=MONO, font_size=17, color=TEAL),
                Text(" → ", font=CN, font_size=17, color=GREY_B),
                Text("Hello", font=MONO, font_size=34, height=0.6, color=GREEN),
            ).arrange(RIGHT, buff=0.08),
            VGroup(
                Text("定宽 ", font=CN, font_size=17, color=GREY_B),
                Text("width=3.0", font=MONO, font_size=17, color=TEAL),
                Text(" → ", font=CN, font_size=17, color=GREY_B),
                Text("Hello", font=MONO, font_size=34, width=3.0, color=RED),
            ).arrange(RIGHT, buff=0.08),
        ).arrange(DOWN, buff=0.45).shift(DOWN * 0.5)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                              lag_ratio=0.15), run_time=1.6)

        note = VGroup(
            Text("实测：stroke_width 默认 ", font=CN, font_size=15, color=GRAY_B),
            Text("0", font=MONO, font_size=15, color=GRAY_B),
            Text("；", font=CN, font_size=15, color=GRAY_B),
            Text("height", font=MONO, font_size=15, color=GRAY_B),
            Text(" / ", font=MONO, font_size=15, color=GRAY_B),
            Text("width", font=MONO, font_size=15, color=GRAY_B),
            Text(" 定尺寸不如 ", font=CN, font_size=15, color=GRAY_B),
            Text("font_size", font=MONO, font_size=15, color=GRAY_B),
            Text(" 直观。", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.8)
