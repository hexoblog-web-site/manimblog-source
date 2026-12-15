from manim import *

CN = "STLiti"
MONO = "Consolas"


class RotateDrawsCircle(Scene):
    """旋转画圆：笔尖绕针转一圈，Arc 随角度增大而生长；Circle.point_at_angle 标方向。0.22.1 实跑。"""

    def construct(self):
        title = VGroup(
            Text("旋转画圆：从 0 到 2π", font=CN, font_size=29, color=BLUE_B),
            Text("  ValueTracker · always_redraw", font=MONO, font_size=16, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)

        center = np.array([-2.6, -0.15, 0.0])
        r = 1.85
        needle = Dot(point=center, radius=0.11, color=RED)
        theta = ValueTracker(0)

        def pen_pos():
            t = theta.get_value()
            return center + r * np.array([np.cos(t), np.sin(t), 0.0])

        pen = Dot(point=pen_pos(), radius=0.11, color=GREEN)
        pen.add_updater(lambda m: m.move_to(pen_pos()))
        dl = always_redraw(
            lambda: DashedLine(center, pen.get_center(), color=YELLOW, stroke_width=2)
        )
        arc = always_redraw(
            lambda: Arc(radius=r, start_angle=0, angle=theta.get_value(),
                        arc_center=center, color=BLUE, stroke_width=6)
        )

        self.play(FadeIn(needle, pen, dl), run_time=0.6)
        self.play(theta.animate.set_value(TAU), run_time=3.2, rate_func=linear)
        pen.clear_updaters()

        guide = Circle(radius=r, color=GRAY_E, stroke_width=1).move_to(center)
        self.play(FadeIn(guide, arc), run_time=0.5)

        marks = VGroup()
        for ang, lab in [(0, "0"), (PI / 2, "PI/2"), (PI, "PI"), (3 * PI / 2, "3PI/2")]:
            pt = guide.point_at_angle(ang)
            dot = Dot(point=pt, radius=0.075, color=YELLOW)
            cap = Text(lab, font=MONO, font_size=13, color=YELLOW).next_to(pt, UR, buff=0.08)
            marks.add(dot, cap)
        self.play(FadeIn(marks), run_time=0.6)

        note = VGroup(
            Text("point_at_angle 只在 ", font=CN, font_size=14, color=GRAY_B),
            Text("Circle", font=MONO, font_size=14, color=GRAY_B),
            Text(" 上；", font=CN, font_size=14, color=GRAY_B),
            Text("Rotating(mobject, angle, about_point=...)", font=MONO, font_size=12, color=GRAY_B),
            Text(" 只转对象不留轨迹", font=CN, font_size=14, color=GRAY_B),
        ).arrange(RIGHT, buff=0.03).to_edge(DOWN, buff=0.34)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
