# -*- coding: utf-8 -*-
"""resolution 管球面片数：res_u*res_v，默认(8,8)=64 面，points 恒空。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Dot3DResolution(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-55 * DEGREES)
        title = self.hud(cn("resolution 越大，球面越圆滑", 26).to_edge(
            UP, buff=0.26))
        specs = [((4, 4), BLUE_C, "(4,4) -> 16"),
                 ((8, 8), TEAL_C, "(8,8) -> 64"),
                 ((20, 12), ORANGE, "(20,12) -> 240")]
        group = VGroup()
        for res, col, _ in specs:
            d = Dot3D(radius=0.6, color=col, resolution=res)
            group.add(d)
        group.arrange(RIGHT, buff=2.0)
        self.add(group)
        self.play(FadeIn(title), run_time=0.6)

        labels = VGroup(*[
            mono(t, 16, col).move_to(LEFT * 3.8 + DOWN * 1.7 + RIGHT * i * 3.8)
            for i, (_, col, t) in enumerate(specs)
        ])
        self.hud(labels)
        self.play(FadeIn(labels), run_time=0.5)

        c0 = cap("len(dot.list_of_faces) = ru*rv",
                 "球面面片数 = resolution 两维相乘，points 长度恒 0", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.4)
