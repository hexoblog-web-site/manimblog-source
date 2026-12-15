# -*- coding: utf-8 -*-
"""fill_opacity 与 stroke_width：两个外观参数，默认 0.75 与 0。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CubeStyle(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-55 * DEGREES)
        title = self.hud(cn("透明度与描边，各管一层", 26).to_edge(
            UP, buff=0.26))
        specs = [
            (0.25, 0, BLUE_C, "op 0.25"),
            (0.75, 0, TEAL_C, "op 0.75"),
            (0.75, 3, ORANGE, "op 0.75  sw 3"),
        ]
        cubes = VGroup()
        for op, sw, col, _ in specs:
            cubes.add(Cube(side_length=1.6, fill_color=col,
                           fill_opacity=op, stroke_width=sw))
        cubes.arrange(RIGHT, buff=1.3)
        self.add(cubes)
        self.play(FadeIn(title), run_time=0.6)
        self.move_camera(phi=58 * DEGREES, theta=-55 * DEGREES, run_time=1.4)

        labels = VGroup(*[
            mono(t, 15, col).move_to(
                LEFT * 4.0 + DOWN * 2.4 + RIGHT * i * 4.0)
            for i, (_, _, col, t) in enumerate(specs)
        ])
        self.hud(labels)
        self.play(FadeIn(labels), run_time=0.5)

        c0 = cap("fill_opacity=0.75  stroke_width=0",
                 "默认值：填充四分之三透明，不画描边", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
