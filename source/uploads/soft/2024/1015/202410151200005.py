# -*- coding: utf-8 -*-
"""基础直角三角形：Polygon 描点 + RightAngle 直角标记 + 顶点与边标签。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BasicRightTriangle(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=1 * DEGREES, theta=-90 * DEGREES)
        title = self.hud(cn("基础直角三角形：描点与直角标记", 26).to_edge(
            UP, buff=0.26))
        A = [-2, -1, 0]
        B = [2, -1, 0]
        C = [-2, 2, 0]
        tri = Polygon(A, B, C, color=BLUE, fill_opacity=0.25)
        mark = RightAngle(Line(A, B), Line(A, C),
                          length=0.35, color=RED, stroke_width=4)
        lab = VGroup(
            mono("A", 20).next_to(A, DL, buff=0.14),
            mono("B", 20).next_to(B, DOWN, buff=0.14),
            mono("C", 20).next_to(C, LEFT, buff=0.14),
        )
        sides = VGroup(
            mono("a", 20).next_to(Line(A, B), DOWN, buff=0.14),
            mono("b", 20).next_to(Line(A, C), LEFT, buff=0.14),
            mono("c", 20).next_to(Line(B, C).get_center(), UR, buff=0.12),
        )
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(tri), run_time=1.0)
        c0 = cap("Polygon(A, B, C, fill_opacity=0.25)",
                 "三个顶点直接给屏幕坐标，A 处两条边垂直")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)
        self.play(Create(mark), run_time=0.8)
        c1 = cap("RightAngle(Line(A,B), Line(A,C), length=0.35)",
                 "length 变成 elbow 半径，画出小方块直角标记", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c1), run_time=0.3)
        self.play(Write(lab), run_time=1.0)
        self.play(Write(sides), run_time=1.0)
        c2 = cap("A, B, C  /  a, b, c",
                 "顶点用 Consolas 单字母，中文说明走 STLiti", TEAL_C)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(2.0)
