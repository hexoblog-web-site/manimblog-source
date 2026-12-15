from manim import *


def title_block(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class OneToMany(Scene):
    def construct(self):
        self.add(title_block("一个圆，变成三个圆", "TransformFromCopy: copy first, then morph"))

        src = Circle(radius=0.72, color=YELLOW, stroke_width=7)
        src.set_fill(YELLOW, opacity=0.32).move_to(LEFT * 4.0)

        targets = VGroup(
            Circle(radius=0.55, color=BLUE, stroke_width=6)
            .set_fill(BLUE, opacity=0.38)
            .move_to(RIGHT * 2.90 + UP * 1.95),
            Circle(radius=0.55, color=TEAL, stroke_width=6)
            .set_fill(TEAL, opacity=0.38)
            .move_to(RIGHT * 4.59 + DOWN * 0.98),
            Circle(radius=0.55, color=PINK, stroke_width=6)
            .set_fill(PINK, opacity=0.38)
            .move_to(RIGHT * 1.21 + DOWN * 0.98),
        )

        lab = Text("源对象", font="STLiti", font_size=20, color=YELLOW)
        lab.next_to(src, DOWN, buff=0.55)

        self.play(Create(src), FadeIn(lab), run_time=0.8)
        self.wait(0.2)

        self.play(
            TransformFromCopy(src, targets[0]),
            TransformFromCopy(src, targets[1]),
            TransformFromCopy(src, targets[2]),
            run_time=2.4,
        )
        self.play(
            FadeIn(foot("三份副本各自变形，黄色源对象原地不动")),
            run_time=0.5,
        )
        self.wait(1.5)
