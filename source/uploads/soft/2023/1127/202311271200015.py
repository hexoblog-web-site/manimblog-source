from manim import *

CN = "STLiti"
MONO = "Consolas"


class CodeManualHighlight(Scene):
    """t2c/t2w 手动高亮对比：Text 的局部着色 vs Code 由 Pygments 自动着色。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("高亮对比：", font=CN, font_size=28, color=BLUE_B),
            Text("t2c/t2w vs Code", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 左：Text 手动局部着色（t2c / t2w）
        manual_cap = VGroup(
            Text("手动：", font=CN, font_size=17, color=TEAL),
            Text("Text(t2c)", font=MONO, font_size=17, color=TEAL),
        ).arrange(RIGHT, buff=0.08).move_to(UP * 2.2 + LEFT * 3.3)
        manual = Text(
            "def hello():", font=MONO, font_size=24,
            t2c={"def": RED_B, "hello": GOLD_B},
        ).move_to(UP * 1.4 + LEFT * 3.3)
        self.play(FadeIn(manual_cap), FadeIn(manual), run_time=0.8)

        # 右：Code 由 Pygments 自动着色（paragraph_config 的 color 会被忽略）
        auto_cap = VGroup(
            Text("自动：", font=CN, font_size=17, color=GOLD),
            Text("Code(style)", font=MONO, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.08).move_to(UP * 2.2 + RIGHT * 3.3)
        auto = Code(
            code_string="def hello():", language="python", formatter_style="vim",
            paragraph_config={"font": MONO, "font_size": 24, "color": RED},
        ).scale(0.85).move_to(UP * 1.4 + RIGHT * 3.3)
        self.play(FadeIn(auto_cap), FadeIn(auto), run_time=0.8)

        # t2w 字重单独演示
        wcap = VGroup(
            Text("字重：", font=CN, font_size=16, color=BLUE_B),
            Text("t2w", font=MONO, font_size=16, color=BLUE_B),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 0.15 + LEFT * 4.3)
        weights = Text(
            "BOLD", font=MONO, font_size=30,
            t2w={"B": "BOLD", "O": "NORMAL", "L": "BOLD"},
        ).move_to(DOWN * 0.95 + LEFT * 4.2)
        self.play(FadeIn(wcap), FadeIn(weights), run_time=0.7)

        note = VGroup(
            Text("实测：", font=CN, font_size=13.5, color=YELLOW),
            Text("t2c", font=MONO, font_size=13.5, color=YELLOW),
            Text(" 把命中字符拆成独立 submobject；", font=CN, font_size=13.5, color=YELLOW),
            Text("paragraph_config[color]", font=MONO, font_size=13.5, color=YELLOW),
            Text(" 被强制忽略", font=CN, font_size=13.5, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.5)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.4)
