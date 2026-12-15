# -*- coding: utf-8 -*-
"""151-2 实证：ValueTracker 同时驱动矩形和动点，x*y 恒为 25。"""
from manim import *


class TrackerDrivesRectangle(Scene):
    def construct(self):
        title = Text("ValueTracker 一变，矩形和动点一起变", font_size=29, color=WHITE)
        title.to_edge(UP, buff=0.35)

        ax = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 10, 2],
            x_length=5.6,
            y_length=5.6,
            axis_config={"include_tip": False, "stroke_width": 2},
        ).shift(LEFT * 2.6 + DOWN * 0.35)
        ax_label = Text("y = 25 / x", font_size=18, color=YELLOW_D)
        ax_label.next_to(ax, UP, buff=0.18).shift(RIGHT * 1.2)

        k = 25
        t = ValueTracker(5.0)

        graph = ax.plot(
            lambda x: k / x,
            color=YELLOW_D,
            x_range=[k / 10, 10.0, 0.01],
            use_smoothing=False,
        )

        def corner():
            return ax.c2p(t.get_value(), k / t.get_value())

        def get_rectangle():
            x, y = t.get_value(), k / t.get_value()
            pts = [
                ax.c2p(x, y),
                ax.c2p(0, y),
                ax.c2p(0, 0),
                ax.c2p(x, 0),
            ]
            polygon = Polygon(*pts)
            polygon.set_fill(BLUE_D, opacity=0.45)
            polygon.set_stroke(YELLOW_B, width=2)
            return polygon

        polygon = always_redraw(get_rectangle)
        move_dot = Dot(color=RED, radius=0.10)
        move_dot.add_updater(lambda m: m.move_to(corner()))
        move_dot.set_z_index(10)

        guides = always_redraw(
            lambda: ax.get_lines_to_point(corner(), color=GREY_B)
        )

        cap_x = Text("x", font_size=19, color=BLUE_B)
        num_x = DecimalNumber(5.00, num_decimal_places=2,
                              font_size=28, color=BLUE_B)
        cap_y = Text("y = 25 / x", font_size=19, color=GREEN_B)
        num_y = DecimalNumber(5.00, num_decimal_places=2,
                              font_size=28, color=GREEN_B)
        cap_s = Text("矩形面积 x · y", font_size=19, color=YELLOW_B)
        num_s = DecimalNumber(25.00, num_decimal_places=2,
                              font_size=30, color=YELLOW_B)

        num_x.add_updater(lambda m: m.set_value(t.get_value()))
        num_y.add_updater(lambda m: m.set_value(k / t.get_value()))
        num_s.add_updater(lambda m: m.set_value(
            t.get_value() * (k / t.get_value())))

        panel = VGroup(
            cap_x, num_x, cap_y, num_y, cap_s, num_s
        ).arrange(DOWN, buff=0.30, aligned_edge=LEFT)
        panel.move_to(RIGHT * 3.9 + DOWN * 0.25)

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(ax), FadeIn(ax_label), Create(graph), run_time=1.0)
        self.add(polygon, guides, move_dot)
        self.add(num_x, num_y, num_s)
        self.play(FadeIn(cap_x, cap_y, cap_s), run_time=0.5)
        self.wait(0.4)

        self.play(t.animate.set_value(8.0), run_time=2.2, rate_func=linear)
        self.wait(0.4)
        self.play(t.animate.set_value(3.125), run_time=2.4, rate_func=linear)
        self.wait(0.4)
        self.play(t.animate.set_value(5.0), run_time=1.4, rate_func=linear)
        self.wait(0.5)
