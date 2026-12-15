# -*- coding: utf-8 -*-
"""Arrow3D 继承 Line3D：杆身 + Cone 尖；height 是绝对长度，base_radius 读不到。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class Arrow3DStyle(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("Arrow3D = 圆柱杆 + 锥形尖", 26).to_edge(
            UP, buff=0.26))
        arrows = VGroup(
            Arrow3D(start=[-2, -1, 0], end=[-0.5, 1, 1], thickness=0.04,
                    height=0.25, base_radius=0.1, color=BLUE_C),
            Arrow3D(start=[0.5, -1, 0], end=[2, 1, 1], thickness=0.08,
                    height=0.5, base_radius=0.18, color=ORANGE),
        )
        self.add(arrows)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(arrows[0]), Create(arrows[1]), run_time=1.4)

        c0 = cap("height=0.25 / 0.5  base_radius=0.1 / 0.18",
                 "height 管锥尖长度，base_radius 管锥尖底面半径", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("arrow.cone  arrow.height",
                 "锥尖是 cone 子对象；arrow.height 读到绝对长度", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.4)
