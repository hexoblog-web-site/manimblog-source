# -*- coding: utf-8 -*-
"""勾股定理：3-4-5 直角三角形，直角标记与平方和验证。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Pythagorean(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=1 * DEGREES, theta=-90 * DEGREES)
        title = self.hud(cn("勾股定理：a^2 + b^2 = c^2", 26).to_edge(
            UP, buff=0.26))
        A = [-1.5, -2, 0]
        B = [1.5, -2, 0]
        C = [-1.5, 2, 0]
        tri = Polygon(A, B, C, color=BLUE, fill_opacity=0.18)
        mark = RightAngle(Line(A, B), Line(A, C),
                          length=0.3, color=RED, stroke_width=4)
        nums = VGroup(
            mono("3", 22).next_to(Line(A, B), DOWN, buff=0.14),
            mono("4", 22).next_to(Line(A, C), LEFT, buff=0.14),
            mono("5", 22).next_to(Line(B, C), UR, buff=0.14),
        )
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(tri), Create(mark), run_time=1.0)
        self.play(Write(nums), run_time=0.8)
        c0 = cap("A=(-1.5,-2)  B=(1.5,-2)  C=(-1.5,2)",
                 "直角边 3 与 4，斜边 5，直角标记落在 A 点")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)
        eq = mono("a^2 + b^2 = c^2", 34).move_to(UP * 0.1)
        self.play(Write(eq), run_time=1.0)
        c1 = cap("3^2 + 4^2 = 5^2  ->  9 + 16 = 25",
                 "两直角边平方和等于斜边平方", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.0)
        self.play(FadeOut(eq), run_time=0.4)
        eq2 = mono("25 = 25", 40, TEAL_C).move_to(UP * 0.1)
        self.play(Write(eq2), run_time=0.8)
        self.wait(1.5)
