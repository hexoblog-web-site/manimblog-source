# -*- coding: utf-8 -*-
"""direction / set_direction / get_direction：先撤销旧旋转，再转新方向。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ConeDirection(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-55 * DEGREES)
        title = self.hud(cn("锥尖朝向：direction 决定", 26).to_edge(
            UP, buff=0.26))
        cone = Cone(base_radius=0.8, height=1.8, fill_color=BLUE_C,
                    fill_opacity=0.85, checkerboard_colors=False,
                    stroke_width=0, resolution=20)
        self.add(cone)
        self.play(FadeIn(title), run_time=0.6)
        self.move_camera(phi=58 * DEGREES, theta=-35 * DEGREES, run_time=1.4)

        c0 = cap("direction = Z_AXIS",
                 "默认锥尖朝 +Z", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c0), run_time=0.3)

        for direction, code in [
            (RIGHT, "set_direction(RIGHT)"),
            (UP + RIGHT, "set_direction([1, 1, 0])"),
            (Z_AXIS, "set_direction(Z_AXIS)"),
        ]:
            target = cone.copy().set_direction(direction)
            c = cap(code, "内部先撤销旧旋转，再转新的", ORANGE)
            self.hud(c)
            self.play(Transform(cone, target), FadeIn(c), run_time=1.2)
            self.wait(0.9)
            self.play(FadeOut(c), run_time=0.3)

        c2 = cap("get_direction()",
                 "返回的是传入向量，不是单位向量", TEAL_C)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.5)
