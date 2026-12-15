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


def make_sun(r):
    g = VGroup(Circle(radius=r, color=YELLOW, fill_opacity=1, stroke_width=0))
    for i in range(12):
        a = i * TAU / 12
        p1 = r * 1.25 * np.array([np.cos(a), np.sin(a), 0])
        p2 = r * 1.7 * np.array([np.cos(a), np.sin(a), 0])
        g.add(Line(p1, p2, color=YELLOW, stroke_width=6))
    return g


class RevolutionAboutPoint(Scene):
    """公转：Rotate 的 about_point 把旋转中心从自身改到太阳（0.22.1 interpolate 实测）。"""

    def construct(self):
        title = VGroup(
            Text("公转：", font=CN, font_size=29, color=BLUE_B),
            Text("Rotate(earth, about_point=sun.get_center())",
                 font=MONO, font_size=16, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        sun = make_sun(0.62)
        orbit = Circle(radius=2.65, color=GREY_B, stroke_width=1.6,
                       stroke_opacity=0.5)
        earth = make_earth(0.42).move_to(sun.get_center() + RIGHT * 2.65)
        earth.add(Dot(radius=0.07, color=RED).move_to(earth.get_center() + UP * 0.38))

        sun_lab = Text("太阳", font=CN, font_size=15, color=YELLOW).next_to(sun, DOWN, buff=0.16)
        self.play(FadeIn(sun), Create(orbit), FadeIn(earth), FadeIn(sun_lab), run_time=0.8)

        self.play(Rotate(earth, angle=TAU, axis=OUT,
                         about_point=sun.get_center(),
                         run_time=5.0, rate_func=linear))

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B),
            Text("about_point", font=MONO, font_size=15, color=GOLD),
            Text(" 把旋转中心从自身改到太阳；", font=CN, font_size=15, color=GREY_B),
            Text("axis=IN", font=MONO, font_size=15, color=BLUE_B),
            Text(" 则为顺时针。", font=CN, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.45)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.9)
