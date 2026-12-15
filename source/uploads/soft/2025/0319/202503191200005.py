# -*- coding: utf-8 -*-
"""set_direction 改主轴方向，反复调用不会累积。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class SetDirection(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-38 * DEGREES)
        title = self.hud(cn("方向变了，圆柱会整体转过去", 26).to_edge(UP, buff=0.26))
        c = Cylinder(radius=0.85, height=2.6, color=TEAL_C,
                     checkerboard_colors=False, stroke_width=0)
        self.add(c)
        self.play(FadeIn(title), run_time=0.8)
        self.wait(0.5)

        c1 = self.hud(cap("direction=Z_AXIS", "默认立着，主轴是 z 方向"))
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.2)

        c2 = self.hud(cap("set_direction(RIGHT)", "主轴换成 x 方向，管子横过来"))
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        flat = c.copy().set_direction(RIGHT)
        self.play(Transform(c, flat), run_time=2.2, rate_func=smooth)
        self.wait(1.0)

        c3 = self.hud(cap("set_direction([1, 1, 0])", "斜着放，端面也跟着一起转"))
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        tilt = c.copy().set_direction(np.array([1.0, 1.0, 0.0]))
        self.play(Transform(c, tilt), run_time=2.0, rate_func=smooth)
        self.wait(1.0)

        c4 = self.hud(cap("set_direction(Z_AXIS)", "每次都先撤销旧旋转再转新的"))
        self.play(FadeOut(c3), FadeIn(c4), run_time=0.3)
        back = c.copy().set_direction(Z_AXIS)
        self.play(Transform(c, back), run_time=2.0, rate_func=smooth)
        self.wait(1.6)
