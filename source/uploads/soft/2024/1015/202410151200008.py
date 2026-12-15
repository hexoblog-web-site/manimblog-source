# -*- coding: utf-8 -*-
"""直角标记象限：quadrant 经 kwargs 传到父类 Angle，必须是长度为 2 的元组。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class QuadrantMarker(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=1 * DEGREES, theta=-90 * DEGREES)
        title = self.hud(cn("直角标记的象限：标记画在哪一侧", 26).to_edge(
            UP, buff=0.26))
        self.play(FadeIn(title), run_time=0.5)
        A = [-2, -1, 0]
        B = [0, -1, 0]
        C = [-2, 1, 0]
        tri1 = Polygon(A, B, C, color=BLUE, fill_opacity=0.18).shift(LEFT * 3)
        m1 = RightAngle(Line(A, B), Line(A, C), length=0.3,
                        quadrant=(1, 1), color=GREEN).shift(LEFT * 3)
        tri2 = Polygon(A, B, C, color=BLUE, fill_opacity=0.18).shift(RIGHT * 3)
        m2 = RightAngle(Line(A, B), Line(A, C), length=0.3,
                        quadrant=(-1, -1), color=RED).shift(RIGHT * 3)
        self.play(Create(tri1), Create(tri2), run_time=1.0)
        c0 = cap("quadrant=(1,1)  vs  (-1,-1)",
                 "左：默认象限，标记落在三角形内；右：标记落在外部")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)
        self.play(Create(m1), Create(m2), run_time=1.0)
        c1 = cap("RightAngle -> Angle(radius=length, elbow=True)",
                 "quadrant 不是直接参数，经 **kwargs 传给父类 Angle", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c1), run_time=0.3)
        c2 = cap("quadrant=(1, 1)  # tuple",
                 "必须是二元组；传布尔值会 TypeError，四组符号对应四个角", TEAL_C)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(2.0)
