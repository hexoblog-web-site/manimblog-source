# -*- coding: utf-8 -*-
"""side_length 管边长，Cube 不需要 resolution。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CubeSizes(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-55 * DEGREES)
        title = self.hud(cn("边长不同，形状一样", 26).to_edge(
            UP, buff=0.26))
        specs = [(1.0, BLUE_C, "1"), (1.6, TEAL_C, "1.6"),
                 (2.2, ORANGE, "2.2")]
        cubes = VGroup()
        for side, col, _ in specs:
            cubes.add(Cube(side_length=side, fill_color=col,
                           fill_opacity=0.8, stroke_width=0))
        cubes.arrange(RIGHT, buff=1.4)
        self.add(cubes)
        self.play(FadeIn(title), run_time=0.6)
        self.move_camera(phi=58 * DEGREES, theta=-55 * DEGREES, run_time=1.4)

        labels = VGroup(*[
            mono("side = " + n, 16, col).move_to(
                LEFT * 4.2 + DOWN * 2.5 + RIGHT * i * 4.2)
            for i, (_, col, n) in enumerate(specs)
        ])
        self.hud(labels)
        self.play(FadeIn(labels), run_time=0.5)

        c0 = cap("side_length = 1 / 1.6 / 2.2",
                 "六个面同步缩放，宽高深始终相等", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
