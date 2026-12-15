from manim import *

CN = "STLiti"
MONO = "Consolas"


class ReverseAndPartialArc(Scene):
    """反向与局部画弧：angle 是可正可负的增量；Uncreate 反向擦除并默认 remover=True。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("反向与局部画弧", font=CN, font_size=29, color=BLUE_B),
            Text("  Arc / Uncreate", font=MONO, font_size=19, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        arc1 = Arc(radius=1.1, start_angle=0, angle=PI / 2, color=GREEN, stroke_width=7).shift(LEFT * 3.3 + UP * 1.5)
        arc2 = Arc(radius=1.1, start_angle=PI / 2, angle=-PI / 2, color=RED, stroke_width=7).shift(RIGHT * 3.3 + UP * 1.5)
        lab1 = VGroup(
            Text("start=0, angle=PI/2", font=MONO, font_size=14, color=GREEN),
            Text(" 逆时针", font=CN, font_size=14, color=GREEN),
        ).arrange(RIGHT, buff=0.05).next_to(arc1, DOWN, buff=0.28)
        lab2 = VGroup(
            Text("start=PI/2, angle=-PI/2", font=MONO, font_size=13, color=RED),
            Text(" 顺时针", font=CN, font_size=14, color=RED),
        ).arrange(RIGHT, buff=0.05).next_to(arc2, DOWN, buff=0.28)

        self.play(Create(arc1), Create(arc2), run_time=1.8)
        self.play(FadeIn(lab1, lab2), run_time=0.5)

        circle = Circle(radius=0.95, color=BLUE, stroke_width=7).shift(DOWN * 1.55)
        cap = VGroup(
            Text("整圆：", font=CN, font_size=16, color=YELLOW),
            Text("Create", font=MONO, font_size=16, color=YELLOW),
            Text(" → ", font=MONO, font_size=16, color=YELLOW),
            Text("Uncreate", font=MONO, font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.04).next_to(circle, UP, buff=0.25)
        self.play(FadeIn(cap), Create(circle, run_time=1.5))
        self.wait(0.3)
        self.play(Uncreate(circle, run_time=1.5))
        self.wait(0.2)

        note = VGroup(
            Text("angle 是增量（可正可负）；", font=CN, font_size=14, color=GRAY_B),
            Text("point_at_angle(0)=RIGHT", font=MONO, font_size=13, color=GRAY_B),
            Text("；Uncreate 默认 ", font=CN, font_size=14, color=GRAY_B),
            Text("remover=True", font=MONO, font_size=13, color=GRAY_B),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.3)
