from manim import *


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)


class MathTypstSelect(Scene):
    def construct(self):
        self.add(head("MathTypst：用标签选中公式的一部分", "select / {{ ... : label }}"))

        eq = MathTypst(
            r"{{ a^2 : lhs }} + {{ b^2 : mid }} = {{ c^2 : rhs }}",
            font_size=60,
        ).scale(1.3)
        self.play(Write(eq), run_time=2.5)

        for label, color in [
            ("lhs", BLUE),
            ("mid", YELLOW),
            ("rhs", GREEN),
        ]:
            part = eq.select(label)
            box = SurroundingRectangle(part, color=color, buff=0.08)
            self.play(
                part.animate.set_color(color),
                Create(box),
                run_time=2.5,
            )
            self.wait(0.8)
            self.play(FadeOut(box), run_time=0.8)

        self.play(
            FadeIn(foot("select('label') 只改选中子组，不影响整条公式")),
            run_time=1.5,
        )
        self.wait(1.5)
