# -*- coding: utf-8 -*-
"""Prism 继承 Cube，再按 dimensions 三个方向拉伸。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PrismDims(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-55 * DEGREES)
        title = self.hud(cn("Prism：长宽高各给一个", 26).to_edge(
            UP, buff=0.26))
        specs = [
            ([3, 1, 1], BLUE_C, "[3, 1, 1]"),
            ([1, 3, 1], TEAL_C, "[1, 3, 1]"),
            ([1, 1, 3], ORANGE, "[1, 1, 3]"),
        ]
        prisms = VGroup()
        for dims, col, _ in specs:
            prisms.add(Prism(dimensions=dims, fill_color=col,
                             fill_opacity=0.8, stroke_width=0))
        prisms.arrange(RIGHT, buff=1.6)
        self.add(prisms)
        self.play(FadeIn(title), run_time=0.6)
        self.move_camera(phi=58 * DEGREES, theta=-55 * DEGREES, run_time=1.4)

        labels = VGroup(*[
            mono(d, 17, col).move_to(
                LEFT * 4.4 + DOWN * 2.4 + RIGHT * i * 4.4)
            for i, (_, col, d) in enumerate(specs)
        ])
        self.hud(labels)
        self.play(FadeIn(labels), run_time=0.5)

        c0 = cap("rescale_to_fit(value, dim, stretch=True)",
                 "先造边长 2 的立方体，再按维度拉伸", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
