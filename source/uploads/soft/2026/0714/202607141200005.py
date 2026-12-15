from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"
UNIT = 10 / (4 * PI)  # x 与 y 单位长度相等：x_length / (4*pi) = y_length / 4


class AxesTrigBase(Scene):
    """Axes 基础：x_range / y_range / c2p 实测。"""

    def construct(self):
        title = VGroup(
            Text("Axes 基础：", font=CN, font_size=26, color=BLUE_B),
            Text("x_range / y_range / c2p", font=MONO, font_size=21, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        axes = Axes(
            x_range=[0, 4 * PI, PI / 2],
            y_range=[-2, 2, 1],
            x_length=10,
            y_length=4 * UNIT,
            tips=False,
            axis_config={"color": BLUE_B, "stroke_width": 2.5},
        ).shift(RIGHT * 1.0)
        self.play(Create(axes), run_time=1.5)

        x_label = Text("x", font=MONO, font_size=18, color=BLUE_B).next_to(
            axes.c2p(4 * PI, 0), RIGHT, buff=0.12)
        y_label = Text("y", font=MONO, font_size=18, color=BLUE_B).next_to(
            axes.c2p(0, 2), UP, buff=0.12)
        pi_labels = VGroup(*[
            MathTex(r"\pi" if k == 1 else r"%d\pi" % k,
                    font_size=20, color=GREY_B).move_to(axes.c2p(k * PI, -0.32))
            for k in range(1, 5)
        ])
        self.play(FadeIn(VGroup(x_label, y_label, pi_labels)), run_time=0.6)

        p = axes.c2p(PI, 1)
        guides = VGroup(
            DashedLine(axes.c2p(PI, 0), p, color=GREY_A, stroke_width=1.5),
            DashedLine(axes.c2p(0, 1), p, color=GREY_A, stroke_width=1.5),
        )
        dot = Dot(p, radius=0.085, color=YELLOW).set_z_index(5)
        coord = VGroup(
            Text("c2p(", font=MONO, font_size=15, color=YELLOW),
            MathTex(r"\pi", font_size=16, color=YELLOW),
            Text(", 1) = [%.2f, %.2f]" % (p[0], p[1]),
                 font=MONO, font_size=14, color=YELLOW),
        ).arrange(RIGHT, buff=0.03).next_to(p, UR, buff=0.2)
        self.play(Create(guides), FadeIn(dot, coord), run_time=0.9)

        note = VGroup(
            Text("实测：Axes 无 ", font=CN, font_size=15, color=TEAL),
            Text("unit_size", font=MONO, font_size=14, color=TEAL),
            Text("；x/y 单位由 length 除以跨度反算，本例相等 = ", font=CN, font_size=15, color=TEAL),
            Text("%.4f" % UNIT, font=MONO, font_size=14, color=TEAL),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
