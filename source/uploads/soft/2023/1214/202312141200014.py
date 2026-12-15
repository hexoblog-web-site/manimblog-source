from manim import *

CN = "STLiti"
MONO = "Consolas"


class FontSetup(Scene):
    """0.22.1 实跑：font 精确匹配 manimpango.list_fonts；中文 STLiti / 西文 Consolas。"""

    def construct(self):
        title = VGroup(
            Text("字体：font 与 font_size", font=CN, font_size=32, color=BLUE_B),
            Text("font='STLiti' / 'Consolas'", font=MONO, font_size=16, color=BLUE_B),
        ).arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.45)
        self.play(FadeIn(title), run_time=0.5)

        rows = VGroup(
            VGroup(
                Text("中文", font=CN, font_size=16, color=GREY_B),
                Text("文本颜色与字体", font=CN, font_size=38, color=YELLOW),
            ).arrange(RIGHT, buff=0.35),
            VGroup(
                Text("英文", font=CN, font_size=16, color=GREY_B),
                Text("Consolas ABC abc 123", font=MONO, font_size=30, color=TEAL),
            ).arrange(RIGHT, buff=0.35),
            VGroup(
                Text("混排", font=CN, font_size=16, color=GREY_B),
                VGroup(
                    Text("中文用 ", font=CN, font_size=28, color=WHITE),
                    Text("STLiti", font=MONO, font_size=28, color=BLUE_B),
                    Text("，英文用 ", font=CN, font_size=28, color=WHITE),
                    Text("Consolas", font=MONO, font_size=28, color=GOLD_B),
                ).arrange(RIGHT, buff=0.05),
            ).arrange(RIGHT, buff=0.35),
        ).arrange(DOWN, buff=0.85).shift(UP * 0.3)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows],
                              lag_ratio=0.2), run_time=1.5)

        sizes = VGroup(*[
            Text("字%d" % n, font=CN, font_size=n, color=col)
            for n, col in zip((20, 32, 44, 56), (BLUE_B, TEAL, GOLD_B, RED_B))
        ]).arrange(RIGHT, buff=0.6).shift(DOWN * 1.85)
        self.play(FadeIn(sizes), run_time=0.6)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("manimpango.list_fonts()", font=MONO, font_size=14, color=YELLOW),
            Text(" 共 190 个字体；", font=CN, font_size=14, color=YELLOW),
            Text("STLiti / Consolas", font=MONO, font_size=14, color=YELLOW),
            Text(" 各命中 1 条（按全名精确匹配）。", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to([0, -3.05, 0])
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
