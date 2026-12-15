from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"
UNIT = 10 / (4 * PI)


class TrigCompose(Scene):
    """综合：单位圆动点投影，正弦与余弦两条曲线同时逐帧生长。"""

    def construct(self):
        title = VGroup(
            Text("综合：", font=CN, font_size=26, color=BLUE_B),
            Text("一个圆", font=CN, font_size=23, color=RED),
            Text(" 画出 ", font=CN, font_size=22, color=BLUE_B),
            Text("两条曲线", font=CN, font_size=23, color=TEAL),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        axes = Axes(
            x_range=[0, 4 * PI, PI / 2],
            y_range=[-2, 2, 1],
            x_length=10,
            y_length=4 * UNIT,
            tips=False,
            axis_config={"color": BLUE_B, "stroke_width": 2.5},
        ).shift(RIGHT * 1.0)
        labels = VGroup(
            Text("x", font=MONO, font_size=18, color=BLUE_B).next_to(
                axes.c2p(4 * PI, 0), RIGHT, buff=0.12),
            Text("y", font=MONO, font_size=18, color=BLUE_B).next_to(
                axes.c2p(0, 2), UP, buff=0.12),
            *[MathTex(r"\pi" if k == 1 else r"%d\pi" % k,
                      font_size=20, color=GREY_B).move_to(axes.c2p(k * PI, -0.32))
              for k in range(1, 5)],
        )
        x_extend = Line(axes.c2p(-2.5, 0), axes.get_origin(),
                        color=BLUE_B, stroke_width=2.5)
        self.play(Create(axes), Create(x_extend), FadeIn(labels), run_time=1.4)

        unit = axes.x_axis.get_unit_size()
        center = axes.c2p(-1, 0)
        circle = Circle(radius=unit, color=RED, stroke_width=3).move_to(center)
        center_dot = Dot(center, radius=0.055, color=RED).set_z_index(8)
        local_y = DashedLine(axes.c2p(-1, -2), axes.c2p(-1, 2),
                             color=GREY_A, stroke_width=1.5)
        self.play(Create(circle), FadeIn(center_dot, local_y), run_time=0.8)

        t = ValueTracker(0)

        moving = Dot(circle.point_at_angle(0), radius=0.075,
                     color=YELLOW).set_z_index(12)

        def moving_update(mob):
            mob.move_to(circle.point_at_angle(t.get_value() * TAU * 2))

        moving.add_updater(moving_update)
        radius_line = always_redraw(lambda: Line(
            center, moving.get_center(), color=BLUE_B, stroke_width=2))

        origin = axes.get_origin()
        sin_dot = Dot(origin, radius=0.07, color=YELLOW).set_z_index(11)

        def sin_dot_update(mob):
            x = origin[0] + t.get_value() * TAU * 2 * unit
            y = moving.get_center()[1]
            mob.move_to([x, y, 0])

        sin_dot.add_updater(sin_dot_update)

        cos_dot = Dot(axes.c2p(0, 1), radius=0.07, color=TEAL).set_z_index(11)

        def cos_dot_update(mob):
            x = origin[0] + t.get_value() * TAU * 2 * unit
            y = moving.get_center()[0] - center[0]
            mob.move_to([x, y, 0])

        cos_dot.add_updater(cos_dot_update)

        sin_conn = always_redraw(lambda: DashedLine(
            moving.get_center(), sin_dot.get_center(),
            color=YELLOW_A, stroke_width=1.5, dash_length=0.09))
        cos_conn = always_redraw(lambda: DashedLine(
            moving.get_center(), cos_dot.get_center(),
            color=TEAL, stroke_width=1.5, dash_length=0.09,
            stroke_opacity=0.6))

        sin_curve = Line(origin, origin, color=YELLOW, stroke_width=4)

        def sin_curve_update(mob):
            new_point = sin_dot.get_center()
            if np.linalg.norm(new_point - mob.get_end()) > 0.01:
                mob.append_points(Line(mob.get_end(), new_point).points)

        sin_curve.add_updater(sin_curve_update)

        cos_curve = Line(axes.c2p(0, 1), axes.c2p(0, 1),
                         color=TEAL, stroke_width=4)

        def cos_curve_update(mob):
            new_point = cos_dot.get_center()
            if np.linalg.norm(new_point - mob.get_end()) > 0.01:
                mob.append_points(Line(mob.get_end(), new_point).points)

        cos_curve.add_updater(cos_curve_update)

        self.add(radius_line, sin_dot, cos_dot, sin_conn, cos_conn,
                 sin_curve, cos_curve, moving)

        formulas = VGroup(
            MathTex(r"y=\sin(x)", font_size=27, color=YELLOW).move_to(
                RIGHT * 5.0 + UP * 2.35),
            MathTex(r"y=\cos(x)", font_size=27, color=TEAL).move_to(
                RIGHT * 5.0 + UP * 1.75),
        )
        self.play(FadeIn(formulas), run_time=0.4)

        self.play(t.animate.set_value(1), run_time=8.0, rate_func=linear)
        for mob in (moving, sin_dot, cos_dot, sin_curve, cos_curve,
                    sin_conn, cos_conn, radius_line):
            mob.clear_updaters()
        # 收尾收起过长的投影虚线与动点，留下干净的两条曲线
        self.play(FadeOut(sin_conn, cos_conn, radius_line,
                          moving, sin_dot, cos_dot), run_time=0.6)

        note = VGroup(
            Text("取动点 ", font=CN, font_size=15, color=TEAL),
            Text("y", font=MONO, font_size=14, color=YELLOW),
            Text(" 得 sin，取相对圆心的 ", font=CN, font_size=15, color=TEAL),
            Text("x", font=MONO, font_size=14, color=TEAL),
            Text(" 得 cos；逐帧 ", font=CN, font_size=15, color=TEAL),
            Text("append_points", font=MONO, font_size=13, color=TEAL),
            Text(" 接成曲线。", font=CN, font_size=15, color=TEAL),
        ).arrange(RIGHT, buff=0.03).move_to(DOWN * 3.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
