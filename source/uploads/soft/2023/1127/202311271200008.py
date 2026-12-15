from manim import *

CN = "STLiti"
MONO = "Consolas"


class CodeLangStyle(Scene):
    """语言与关键字高亮：同一行代码 python vs c，language 切换 lexer 改变着色。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("语言与高亮：", font=CN, font_size=28, color=BLUE_B),
            Text("language / formatter_style", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        snippet = "def f(): return 1"
        py = Code(
            code_string=snippet, language="python", formatter_style="vim",
            paragraph_config={"font": MONO, "font_size": 22},
        ).scale(0.8).move_to(UP * 0.9 + LEFT * 3.4)
        cl = Code(
            code_string=snippet, language="c", formatter_style="vim",
            paragraph_config={"font": MONO, "font_size": 22},
        ).scale(0.8).move_to(UP * 0.9 + RIGHT * 3.4)
        cap_py = VGroup(
            Text("python：", font=CN, font_size=17, color=TEAL),
            Text("PythonLexer", font=MONO, font_size=17, color=TEAL),
        ).arrange(RIGHT, buff=0.08).next_to(py, UP, buff=0.35)
        cap_c = VGroup(
            Text("c：", font=CN, font_size=17, color=GOLD),
            Text("CLexer", font=MONO, font_size=17, color=GOLD),
        ).arrange(RIGHT, buff=0.08).next_to(cl, UP, buff=0.35)
        self.play(FadeIn(cap_py), FadeIn(cap_c), FadeIn(py), FadeIn(cl), run_time=1.2)

        # 样式名与实测首字符色（vim/github-dark/monokai）
        styles = VGroup(
            VGroup(
                Text("样式：", font=CN, font_size=15, color=BLUE_B),
                Text("vim", font=MONO, font_size=15, color=BLUE_B),
                Text(" → #CDCD00", font=MONO, font_size=15, color=RED_B),
            ).arrange(RIGHT, buff=0.06),
            VGroup(
                Text("样式：", font=CN, font_size=15, color=BLUE_B),
                Text("github-dark", font=MONO, font_size=15, color=BLUE_B),
                Text(" → #FF7B72", font=MONO, font_size=15, color=RED_B),
            ).arrange(RIGHT, buff=0.06),
        ).arrange(DOWN, buff=0.22).move_to(DOWN * 1.35 + LEFT * 3.3)
        self.play(FadeIn(styles), run_time=0.7)

        note = VGroup(
            Text("实测：同一行代码，", font=CN, font_size=13.5, color=YELLOW),
            Text("python", font=MONO, font_size=13.5, color=YELLOW),
            Text(" 给 ", font=CN, font_size=13.5, color=YELLOW),
            Text("def/return", font=MONO, font_size=13.5, color=YELLOW),
            Text(" 上色，", font=CN, font_size=13.5, color=YELLOW),
            Text("c", font=MONO, font_size=13.5, color=YELLOW),
            Text(" 当成普通标识符", font=CN, font_size=13.5, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.75)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.4)
