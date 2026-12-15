from manim import *


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


class TypstDemo(Scene):
    def construct(self):
        self.add(head("ManimCE v0.21.0：Typst 排版支持", "Typst / MathTypst"))

        t1 = Typst("Hello, Typst!", font_size=54).scale(1.4).shift(UP * 1.1)
        t2 = MathTypst(r"a^2 + b^2 = c^2", font_size=54).scale(1.3).shift(DOWN * 0.9)

        self.play(FadeIn(t1, shift=UP * 0.3), run_time=2.5)
        self.play(FadeIn(t2, shift=UP * 0.3), run_time=2.5)
        self.play(
            t1.animate.set_color(YELLOW),
            t2.animate.set_color(BLUE),
            run_time=2.0,
        )
        self.play(
            FadeIn(foot("0.21.0 新增 Typst / MathTypst：无需 LaTeX 即可排版")),
            run_time=1.5,
        )
        self.wait(1.5)
