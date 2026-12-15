# -*- coding: utf-8 -*-
"""checkerboard_colors 默认开，盖掉 fill_color；设 False 才显纯色。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


def mobius(u, v):
    r = 2 + v * np.cos(u / 2)
    return np.array([r * np.cos(u), r * np.sin(u), v * np.sin(u / 2)])


class Checkerboard(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-55 * DEGREES)
        title = self.hud(cn("棋盘格默认开，盖掉 fill_color", 26).to_edge(
            UP, buff=0.26))
        # 左：默认棋盘格；右：关掉棋盘格用纯色
        s1 = Surface(mobius, u_range=[0, TAU], v_range=[-0.6, 0.6],
                     resolution=(20, 7), fill_color=RED, fill_opacity=0.9,
                     stroke_width=0).scale(0.62).shift(LEFT * 2.0)
        s2 = Surface(mobius, u_range=[0, TAU], v_range=[-0.6, 0.6],
                     resolution=(20, 7), checkerboard_colors=False,
                     fill_color=RED, fill_opacity=0.9,
                     stroke_width=0).scale(0.62).shift(RIGHT * 2.0)
        self.add(s1, s2)
        self.play(FadeIn(title), run_time=0.6)

        l1 = cn("默认：蓝棋盘格", 16, YELLOW).move_to(LEFT * 2.0 + DOWN * 1.7)
        l2 = mono("checkerboard_colors=False", 14, TEAL_C).move_to(
            RIGHT * 2.0 + DOWN * 1.7)
        self.hud(l1, l2)
        self.play(FadeIn(l1), FadeIn(l2), run_time=0.5)

        c0 = cap("checkerboard_colors=[BLUE_D, BLUE_E]",
                 "默认值盖掉 fill_color，画面变蓝白格", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.4)
