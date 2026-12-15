from manim import *

CN = "STLiti"
MONO = "Consolas"


class CodeBasic(Scene):
    """Code 基础显示：code_string + language + paragraph_config，中文标题 STLiti / 代码 Consolas。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("基础显示：", font=CN, font_size=28, color=BLUE_B),
            Text("Code", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 代码本体：code_string 传字符串，language 指定语言，字体走 paragraph_config
        code = Code(
            code_string='def hello(s):\n    print(f"Hello {s}!")\n\nhello("Manim")',
            language="python",
            formatter_style="vim",
            paragraph_config={"font": MONO, "font_size": 24, "line_spacing": 0.6},
        ).scale(0.9).move_to(DOWN * 0.5)
        self.play(FadeIn(code), run_time=1.2)

        note = VGroup(
            Text("实测：", font=CN, font_size=14, color=YELLOW),
            Text("code_string", font=MONO, font_size=14, color=YELLOW),
            Text(" 传字符串，", font=CN, font_size=14, color=YELLOW),
            Text("language", font=MONO, font_size=14, color=YELLOW),
            Text(" 指定语言；字体由 ", font=CN, font_size=14, color=YELLOW),
            Text("paragraph_config", font=MONO, font_size=14, color=YELLOW),
            Text(" 控制", font=CN, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.05)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.5)
