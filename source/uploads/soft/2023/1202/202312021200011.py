from manim import *

CN = "STLiti"
MONO = "Consolas"


class MatrixColorBracket(Scene):
    """元素着色与括号：set_row_colors/set_column_colors/get_entries/括号类型。0.22.1 实测。"""

    def construct(self):
        title = VGroup(
            Text("着色与括号：", font=CN, font_size=28, color=BLUE),
            Text("set_row_colors", font=MONO, font_size=19, color=BLUE),
        ).arrange(RIGHT, buff=0.15).to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.5)

        data = [[1, 2], [3, 4]]
        m = Matrix(data)
        self.play(Write(m), run_time=0.8)

        def cap(cn, mono):
            return VGroup(
                Text(cn, font=CN, font_size=17, color=GOLD),
                Text(mono, font=MONO, font_size=17, color=GOLD),
            ).arrange(RIGHT, buff=0.08).move_to(DOWN * 2.35)

        m.set_row_colors(RED, GREEN)
        c = cap("按行着色：", "set_row_colors(RED, GREEN)")
        self.play(FadeIn(c), run_time=0.4)
        self.wait(0.5)

        m2 = Matrix(data)
        m2.set_column_colors(BLUE, YELLOW)
        self.play(Transform(m, m2),
                  Transform(c, cap("按列着色：", "set_column_colors(BLUE, YELLOW)")),
                  run_time=0.8)
        self.wait(0.5)

        m3 = Matrix(data)
        m3.get_entries()[0].set_color(PURPLE)
        m3.get_entries()[3].set_color(ORANGE)
        self.play(Transform(m, m3),
                  Transform(c, cap("单元素：", "get_entries()[i].set_color(...)")),
                  run_time=0.8)
        self.wait(0.5)

        for cn, mono, lb, rb in [
            ("圆括号：", "left_bracket='('  right_bracket=')'", "(", ")"),
            ("花括号：", "'\\\\{' / '\\\\}'", "\\{", "\\}"),
            ("尖括号：", "'\\\\langle' / '\\\\rangle'", "\\langle", "\\rangle"),
        ]:
            mx = Matrix(data, left_bracket=lb, right_bracket=rb)
            self.play(Transform(m, mx), Transform(c, cap(cn, mono)), run_time=0.8)
            self.wait(0.4)

        foot = VGroup(
            Text("实测：", font=CN, font_size=15, color=TEAL),
            Text("get_rows()/get_columns()/get_entries()/get_brackets()", font=MONO, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.08).move_to(DOWN * 3.05)
        self.play(FadeIn(foot), run_time=0.5)
        self.wait(1.0)
