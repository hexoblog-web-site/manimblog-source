# -*- coding: utf-8 -*-
"""z 坐标：Polygon 存的是三维点，转相机就能看出它是斜的。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Polygon3D(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=6 * DEGREES, theta=-20 * DEGREES)
        title = self.hud(cn("z 坐标不会丢：每个点都是三元组", 26).to_edge(
            UP, buff=0.24))
        a, b = [-2.0, -1.2, 0], [2.0, -1.2, 0]
        c, d = [2.0, 1.2, 0.3], [-2.0, 1.2, 1.6]
        floor = Polygon(a, b, [2.0, 1.2, 0], [-2.0, 1.2, 0],
                        color=GREY_B, stroke_width=2, fill_opacity=0.08)
        poly = Polygon(a, b, c, d, color=BLUE, fill_opacity=0.3,
                       stroke_width=5)
        self.play(FadeIn(title), run_time=0.5)
        c0 = self.hud(cap("Polygon(a, b, c, d)",
                          "两个角 z=0，另两个抬到 0.3 和 1.6"))
        self.play(FadeIn(c0), run_time=0.4)
        self.play(Create(floor), run_time=0.9)
        self.play(Create(poly), run_time=1.2)
        self.wait(1.0)

        self.play(FadeOut(c0), run_time=0.3)
        c1 = self.hud(cap("phi=6, theta=-20", "俯视时抬高看不出来，像一张平面图"))
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.4)

        self.play(FadeOut(c1), run_time=0.3)
        c2 = self.hud(cap("move_camera(phi=60, theta=-62)",
                          "转过去，翘起的两个角立刻显形", GREEN_C))
        self.play(FadeIn(c2), run_time=0.4)
        drop = VGroup(
            DashedLine(c, [2.0, 1.2, 0], dash_length=0.12,
                       color=GREY_A, stroke_width=2),
            DashedLine(d, [-2.0, 1.2, 0], dash_length=0.12,
                       color=GREY_A, stroke_width=2))
        drop.set_z_index(-1)
        self.move_camera(phi=60 * DEGREES, theta=-62 * DEGREES, run_time=1.8)
        self.play(Create(drop), run_time=0.7)
        self.wait(1.5)
