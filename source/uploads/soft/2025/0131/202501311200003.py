# -*- coding: utf-8 -*-
"""六个面：flip + shift + apply_matrix(z_to_vector) 摆到六个方向。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CubeFaces(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-55 * DEGREES)
        title = self.hud(cn("六个面是怎么摆出来的", 26).to_edge(
            UP, buff=0.26))
        cube = Cube(side_length=2, fill_opacity=0.35, stroke_width=1.5)
        self.add(cube)
        self.play(FadeIn(title), run_time=0.6)
        self.move_camera(phi=58 * DEGREES, theta=-35 * DEGREES, run_time=1.4)

        cols = [RED, ORANGE, YELLOW, GREEN, BLUE_C, TEAL_C]
        for face, col in zip(cube.submobjects, cols):
            face.set_fill(col, opacity=0.5)

        c0 = cap("IN / OUT / LEFT / RIGHT / UP / DOWN",
                 "六个方向各放一个 Square 面", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        self.play(*[face.animate.shift(v * 0.6)
                    for face, v in zip(cube.submobjects,
                                       [IN, OUT, LEFT, RIGHT, UP, DOWN])],
                  run_time=1.4)
        c1 = cap("face.shift(vect * 0.6)",
                 "把六个面拉开，看清每块是独立方块", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
