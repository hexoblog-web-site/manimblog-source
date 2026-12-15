from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"

SUN_CENTER = DOWN * 0.5
R_EARTH = 2.4
R_MOON = 0.75
K = 5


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


class SunEarthMoonLinkage(Scene):
    """联动：ValueTracker + add_updater 每帧更新；beta=K*alpha，地球 1 圈月亮 5 圈（实测）。"""

    def construct(self):
        title = VGroup(
            Text("联动：", font=CN, font_size=29, color=BLUE_B),
            Text("add_updater + ValueTracker", font=MONO, font_size=18, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        sub = Text("太阳（黄） · 地球（蓝） · 月亮（灰）", font=CN,
                   font_size=14, color=GREY_B).next_to(title, DOWN, buff=0.12)
        self.play(FadeIn(title), FadeIn(sub), run_time=0.5)

        sun = make_sun(0.62).move_to(SUN_CENTER)
        orbit_e = Circle(radius=R_EARTH, color=GREY_B, stroke_width=1.5,
                         stroke_opacity=0.45).move_to(SUN_CENTER)
        earth = make_earth(0.42)
        moon = Circle(radius=0.16, color=GREY_B, fill_opacity=1, stroke_width=0)

        alpha = ValueTracker(PI / 2)

        def earth_pos():
            a = alpha.get_value()
            return SUN_CENTER + R_EARTH * np.array([np.cos(a), np.sin(a), 0])

        def moon_pos():
            a = alpha.get_value()
            beta = K * a
            return earth_pos() + R_MOON * np.array([np.cos(beta), np.sin(beta), 0])

        orbit_m = always_redraw(lambda: Circle(
            radius=R_MOON, color=GREY_B, stroke_width=1.1, stroke_opacity=0.5
        ).move_to(earth_pos()))

        earth.add_updater(lambda m: m.move_to(earth_pos()))
        moon.add_updater(lambda m: m.move_to(moon_pos()))
        earth.update(0)
        moon.update(0)

        self.play(FadeIn(sun), Create(orbit_e), run_time=0.6)
        self.add(orbit_m, earth, moon)
        self.play(alpha.animate.set_value(PI / 2 - TAU),
                  run_time=8.0, rate_func=linear)

        note = VGroup(
            Text("实测：", font=CN, font_size=15, color=GREY_B),
            Text("beta = 5*alpha", font=MONO, font_size=15, color=GOLD),
            Text("，地球 ", font=CN, font_size=15, color=GREY_B),
            Text("1", font=MONO, font_size=15, color=TEAL),
            Text(" 圈时月亮 ", font=CN, font_size=15, color=GREY_B),
            Text("5", font=MONO, font_size=15, color=TEAL),
            Text(" 圈；", font=CN, font_size=15, color=GREY_B),
            Text("add_updater", font=MONO, font_size=15, color=BLUE_B),
            Text(" 每帧更新。", font=CN, font_size=15, color=GREY_B),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.7)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(0.6)
