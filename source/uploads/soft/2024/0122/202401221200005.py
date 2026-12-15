from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"


def make_earth(r):
    g = VGroup(
        Circle(radius=r, color=BLUE_D, fill_color=BLUE_C,
               fill_opacity=1, stroke_width=2)
    )
    for dx, dy, w, h in ((-0.35, 0.3, 0.75, 0.5), (0.38, -0.22, 0.6, 0.42),
                         (-0.1, -0.55, 0.42, 0.26)):
        e = Ellipse(width=w * r, height=h * r, color=GREEN_B,
                    fill_opacity=1, stroke_width=0)
        e.shift(r * np.array([dx, dy, 0]))
        g.add(e)
    return g


class RotationDirection(Scene):
    """自转：Rotate 绕自身中心；axis=OUT 逆时针、axis=IN 顺时针（0.22.1 interpolate 实测）。"""

    def construct(self):
        title = VGroup(
            Text("自转：", font=CN, font_size=29, color=BLUE_B),
            Text("Rotate(earth, axis=OUT / IN)", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        left = make_earth(0.95).shift(LEFT * 3.5 + UP * 0.2)
        right = make_earth(0.95).shift(RIGHT * 3.5 + UP * 0.2)
        # 表面小红点：跟着 VGroup 一起转，用来看清转向
        left.add(Dot(radius=0.09, color=RED).move_to(left.get_center() + UP * 0.85))
        right.add(Dot(radius=0.09, color=RED).move_to(right.get_center() + UP * 0.85))

        lab_l = VGroup(
            Text("逆时针  ", font=CN, font_size=16, color=TEAL),
            Text("axis=OUT", font=MONO, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.06).next_to(left, DOWN, buff=0.28)
        lab_r = VGroup(
            Text("顺时针  ", font=CN, font_size=16, color=GOLD),
            Text("axis=IN", font=MONO, font_size=15, color=GOLD),
        ).arrange(RIGHT, buff=0.06).next_to(right, DOWN, buff=0.28)

        self.play(FadeIn(VGroup(left, right)), run_time=0.6)
        self.play(FadeIn(lab_l), FadeIn(lab_r), run_time=0.4)

        self.play(
            Rotate(left, angle=TAU, axis=OUT, run_time=4.0, rate_func=linear),
            Rotate(right, angle=TAU, axis=IN, run_time=4.0, rate_func=linear),
        )

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B),
            Text("OUT", font=MONO, font_size=15, color=TEAL),
            Text(" 逆时针，", font=CN, font_size=15, color=GREY_B),
            Text("IN", font=MONO, font_size=15, color=GOLD),
            Text(" 顺时针；不设 ", font=CN, font_size=15, color=GREY_B),
            Text("about_point", font=MONO, font_size=15, color=BLUE_B),
            Text(" 时绕自身中心。", font=CN, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.05)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.9)
