# -*- coding: utf-8 -*-
# 174 例三：三维场景里绕原点公转 + 变色
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> EarthOrbit

from manim import *


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=18, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN, buff=0.40)


class RotateAndColor(Animation):
    """旋转的同时做颜色插值。"""

    def __init__(self, mobject, angle=TAU, start_color=BLUE,
                 end_color=RED, about_point=None, **kwargs):
        self.angle = angle
        self.start_color = start_color
        self.end_color = end_color
        self.about_point = about_point
        super().__init__(mobject, **kwargs)

    def interpolate_mobject(self, alpha):
        self.mobject.become(self.starting_mobject)
        center = self.about_point
        if center is None:
            center = self.starting_mobject.get_center()
        self.mobject.rotate(alpha * self.angle, about_point=center)
        col = interpolate_color(self.start_color, self.end_color, alpha)
        self.mobject.set_color(col)


class EarthOrbit(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-50 * DEGREES)
        self.add_fixed_in_frame_mobjects(
            head("三维：绕原点公转，同时由蓝变暖",
                 "ThreeDScene / about_point=ORIGIN")
        )

        sun = Sphere(radius=0.82, resolution=(24, 24)).set_fill(YELLOW, opacity=0.95)
        sun.set_stroke(width=0)
        halo = Circle(radius=1.22, color=GOLD, stroke_width=2, stroke_opacity=0.35)
        orbit = Circle(radius=2.6, color=GREY_B, stroke_width=2, stroke_opacity=0.50)
        earth = Sphere(radius=0.38, resolution=(18, 18)).set_fill(BLUE, opacity=0.95)
        earth.set_stroke(width=0).move_to(RIGHT * 2.6)

        self.play(FadeIn(orbit), run_time=0.9)
        self.play(FadeIn(sun), FadeIn(halo), FadeIn(earth), run_time=1.0)
        # 位移来自 about_point=ORIGIN，颜色来自 interpolate_color，两件事一帧内同时算
        self.play(
            RotateAndColor(earth, angle=TAU, start_color=BLUE, end_color=YELLOW,
                           about_point=ORIGIN, run_time=4.0)
        )
        self.add_fixed_in_frame_mobjects(
            foot("球体各向同性，自转看不出来；公转的位移与颜色变化才是可见的")
        )
        self.wait(1.0)
