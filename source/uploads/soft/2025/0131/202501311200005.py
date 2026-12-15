# -*- coding: utf-8 -*-
"""TwoD 与 ThreeD：机位不动就看不出立体。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class CubeCamera(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=0, theta=-90 * DEGREES)
        title = self.hud(cn("正对着看，只是个正方形", 26).to_edge(
            UP, buff=0.26))
        cube = Cube(side_length=2.2, fill_color=BLUE_C,
                    fill_opacity=0.8, stroke_width=0)
        self.add(cube)
        self.play(FadeIn(title), run_time=0.6)

        c0 = cap("phi = 0", "正视：只能看到正面", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.3)
        self.play(FadeOut(c0), run_time=0.3)

        self.move_camera(phi=70 * DEGREES, theta=-55 * DEGREES, run_time=2.0)
        c1 = cap("phi = 70, theta = -55",
                 "斜机位：三个面同时出现", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c1), run_time=0.3)

        self.move_camera(phi=90 * DEGREES, theta=0, run_time=1.8)
        c2 = cap("phi = 90, theta = 0",
                 "侧视：换一组面，深度感不同", ORANGE)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.6)
