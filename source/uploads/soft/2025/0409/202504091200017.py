# -*- coding: utf-8 -*-
"""set_fill_by_value：按坐标反查取色，axes 必须配套。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(
        Text(code, font="Consolas", font_size=17, color=color),
        cn(text, 17, color),
    ).arrange(DOWN, buff=0.08).to_edge(DOWN, buff=0.24)


AXCFG = {"include_numbers": False, "stroke_width": 1.8, "color": GREY_B}
CS = [(BLUE_E, -1.5), (TEAL, 0.0), (ORANGE, 1.5)]


class ValueByZ(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=64 * DEGREES, theta=-58 * DEGREES,
                                    zoom=1.0)
        ax = ThreeDAxes(x_range=[-2, 2, 1], y_range=[-2, 2, 1],
                        z_range=[-2, 2, 1], x_length=6.8, y_length=6.8,
                        z_length=3.8, axis_config=AXCFG)
        ax2 = ThreeDAxes(x_range=[-2, 2, 1], y_range=[-2, 2, 1],
                         z_range=[-30, 30, 1], x_length=6.8, y_length=6.8,
                         z_length=3.8, axis_config=AXCFG)
        ax.shift(UP * 0.2)
        ax2.shift(UP * 0.2)

        def saddle(u, v):
            return ax.c2p(u, v, 1.1 * u * v)

        kw = dict(u_range=[-1.3, 1.3], v_range=[-1.3, 1.3], resolution=(12, 12),
                  checkerboard_colors=False, stroke_color=GREY_B,
                  stroke_width=0.5)
        surf = Surface(saddle, **kw)
        surf.set_fill_by_value(axes=ax, colorscale=CS, axis=2)

        title = cn("每个面按自己的 z 值取色", 26).to_edge(UP, buff=0.26)
        c0 = cap("colorscale = [(BLUE_E, -1.5), (TEAL, 0), (ORANGE, 1.5)]",
                 "面中点先反查坐标，再在锚点之间插值", color=YELLOW)
        self.add_fixed_in_frame_mobjects(title, c0)
        self.play(FadeIn(ax), run_time=0.8)
        self.play(FadeIn(surf), FadeIn(c0), run_time=1.2)
        self.wait(0.6)

        c1 = cap("axis = 2", "转到侧面：冷暖分界跟着高度走")
        self.add_fixed_in_frame_mobjects(c1)
        self.play(FadeOut(c0), run_time=0.25)
        self.play(FadeIn(c1), run_time=0.3)
        self.move_camera(phi=64 * DEGREES, theta=-18 * DEGREES, run_time=2.6)
        self.wait(0.7)

        wrong = Surface(saddle, **kw)
        wrong.set_fill_by_value(axes=ax2, colorscale=CS, axis=2)
        new_cols = [f.get_fill_color() for f in wrong.list_of_faces]

        c2 = cap("z_range = [-30, 30]", "同一个曲面换个 axes，颜色全被挤到两端")
        self.add_fixed_in_frame_mobjects(c2)
        self.play(FadeOut(c1), run_time=0.25)
        self.play(FadeIn(c2), run_time=0.3)
        self.play(*[f.animate.set_fill(c)
                    for f, c in zip(surf.list_of_faces, new_cols)],
                  run_time=1.8)
        self.wait(1.2)
