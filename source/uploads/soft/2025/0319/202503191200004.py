# -*- coding: utf-8 -*-
"""show_ends 控制两个端面，add_bases 可以补，也可以重复补。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class EndCaps(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-32 * DEGREES)
        title = self.hud(cn("端面是两个圆，不是曲面的封口", 26).to_edge(UP, buff=0.26))
        c = Cylinder(radius=1.3, height=2.6, show_ends=False,
                     fill_opacity=0.35, stroke_width=0, color=BLUE_C,
                     checkerboard_colors=False)
        self.add(c)
        self.play(FadeIn(title), run_time=0.8)
        self.wait(0.6)

        c1 = self.hud(cap("show_ends=False", "只有侧壁，从上往下看能直接看穿"))
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.6)

        c2 = self.hud(cap("add_bases()", "补上两个 Circle，填满端面"))
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.3)
        c.add_bases()
        self.play(FadeIn(c.base_top), FadeIn(c.base_bottom), run_time=1.2)
        self.wait(1.4)

        c3 = self.hud(cap("add_bases() x2", "端面变成四层，半透明时颜色立刻加深"))
        self.play(FadeOut(c2), FadeIn(c3), run_time=0.3)
        c.add_bases()
        self.play(FadeIn(c.base_top), FadeIn(c.base_bottom), run_time=1.2)
        self.wait(1.4)

        c4 = self.hud(cap("len(c.submobjects)", "侧壁 576 个四边形，加上 4 个端面"))
        self.play(FadeOut(c3), FadeIn(c4), run_time=0.3)
        self.move_camera(phi=30 * DEGREES, theta=-60 * DEGREES, run_time=2.4)
        self.wait(1.2)
