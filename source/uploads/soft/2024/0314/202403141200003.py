from manim import *

CN = "STLiti"
MONO = "Consolas"


class FormulaSpacing(Scene):
    """arg_separator：多个公式之间的间隔。默认一个空格，\\quad 四个空格。"""

    def construct(self):
        title = VGroup(
            Text("公式之间的间隔", font=CN, font_size=34, color=BLUE_B),
            Text("  arg_separator", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 三行：默认空格 / \quad / \qquad
        t_default = MathTex("z", "=", r"\sqrt{x^2+y^2}", font_size=46)
        t_quad = MathTex("z", "=", r"\sqrt{x^2+y^2}",
                         arg_separator=r"\quad", font_size=46)
        t_qquad = MathTex("z", "=", r"\sqrt{x^2+y^2}",
                          arg_separator=r"\qquad", font_size=46)
        labels = (
            VGroup(Text("默认空格：", font=CN, font_size=26, color=TEAL),
                   Text("' '", font=MONO, font_size=24, color=GREY_B)).arrange(RIGHT, buff=0.15),
            VGroup(Text("四倍空格：", font=CN, font_size=26, color=TEAL),
                   Text(r"\quad", font=MONO, font_size=24, color=BLUE)).arrange(RIGHT, buff=0.15),
            VGroup(Text("八倍空格：", font=CN, font_size=26, color=TEAL),
                   Text(r"\qquad", font=MONO, font_size=24, color=MAROON)).arrange(RIGHT, buff=0.15),
        )
        rows = VGroup()
        for lab, tex in zip(labels, (t_default, t_quad, t_qquad)):
            rows.add(VGroup(lab, tex).arrange(RIGHT, buff=0.9))
        rows.arrange(DOWN, buff=0.75).shift(DOWN * 0.35)

        self.play(
            LaggedStart(*[FadeIn(row, shift=RIGHT * 0.2) for row in rows],
                        lag_ratio=0.3),
            run_time=1.6,
        )
        tip = VGroup(
            Text("每多传一段字符串，就多一个间隔：", font=CN, font_size=18, color=GREY_B),
            Text("arg_separator", font=MONO, font_size=18, color=BLUE),
        ).arrange(RIGHT, buff=0.15).move_to(DOWN * 3.45)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(2.2)
