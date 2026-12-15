# -*- coding: utf-8 -*-
"""扭转角度对比：不扭转 / 半扭转(莫比乌斯) / 整扭转，看 u/2 的作用。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def band(u, v, half_twist):
    r = 2 + v * np.cos(u * half_twist / 2)
    return np.array([r * np.cos(u), r * np.sin(u),
                     v * np.sin(u * half_twist / 2)])


class TwistCompare(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-55 * DEGREES)
        title = self.hud(cn("扭转系数决定环的形状", 26).to_edge(
            UP, buff=0.26))
        specs = [(0, BLUE_C, "twist = 0"), (1, TEAL_C, "twist = 1/2"),
                 (2, ORANGE, "twist = 1")]
        group = VGroup()
        for k, col, _ in specs:
            f = lambda u, v, k=k: band(u, v, k)
            group.add(Surface(f, u_range=[0, TAU], v_range=[-0.5, 0.5],
                              resolution=(20, 6), checkerboard_colors=False,
                              fill_color=col, fill_opacity=0.85,
                              stroke_width=0).scale(0.62))
        group.arrange(RIGHT, buff=0.9)
        self.add(group)
        self.play(FadeIn(title), run_time=0.6)

        labels = VGroup(*[
            mono(t, 15, col).move_to(LEFT * 3.6 + DOWN * 2.0 + RIGHT * i * 3.6)
            for i, (_, col, t) in enumerate(specs)
        ])
        self.hud(labels)
        self.play(FadeIn(labels), run_time=0.5)

        c0 = cap("cos(u*k/2), sin(u*k/2)",
                 "k=0 普通圆环，k=1 才是半扭转的莫比乌斯环", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.4)
