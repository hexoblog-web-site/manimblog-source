from manim import *

CN = "STLiti"
MONO = "Consolas"


class CodeLineNumbers(Scene):
    """行号与缩放：add_line_numbers / line_numbers_from，行号是 Paragraph，无 line_no_buff。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("行号与缩放：", font=CN, font_size=28, color=BLUE_B),
            Text("add_line_numbers", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        snippet = 'def hello(s):\n    print(f"Hello {s}!")\n\nhello("Manim")'
        numbered = Code(
            code_string=snippet, language="python", formatter_style="vim",
            add_line_numbers=True, line_numbers_from=5,
            paragraph_config={"font": MONO, "font_size": 20, "line_spacing": 0.5},
        ).scale(0.72).move_to(UP * 0.65 + LEFT * 3.5)
        plain = Code(
            code_string=snippet, language="python", formatter_style="vim",
            add_line_numbers=False,
            paragraph_config={"font": MONO, "font_size": 20, "line_spacing": 0.5},
        ).scale(0.72).move_to(UP * 0.65 + RIGHT * 3.5)
        cap_n = VGroup(
            Text("带行号：", font=CN, font_size=16, color=TEAL),
            Text("from=5", font=MONO, font_size=16, color=TEAL),
        ).arrange(RIGHT, buff=0.08).next_to(numbered, UP, buff=0.3)
        cap_p = VGroup(
            Text("无行号：", font=CN, font_size=16, color=GOLD),
            Text("add_line_numbers=False", font=MONO, font_size=16, color=GOLD),
        ).arrange(RIGHT, buff=0.08).next_to(plain, UP, buff=0.3)
        self.play(FadeIn(cap_n), FadeIn(cap_p), FadeIn(numbered), FadeIn(plain), run_time=1.2)

        note = VGroup(
            Text("实测：", font=CN, font_size=13.5, color=YELLOW),
            Text("line_numbers", font=MONO, font_size=13.5, color=YELLOW),
            Text(" 是 ", font=CN, font_size=13.5, color=YELLOW),
            Text("Paragraph", font=MONO, font_size=13.5, color=YELLOW),
            Text("，每行一个数字；旧参数 ", font=CN, font_size=13.5, color=YELLOW),
            Text("line_no_buff", font=MONO, font_size=13.5, color=YELLOW),
            Text(" 已移除", font=CN, font_size=13.5, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.4)
