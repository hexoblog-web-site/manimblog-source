# -*- coding: utf-8 -*-
"""单面性：沿 v=+w 走一圈回到 v=-w，证明只有一个面、一条边界。"""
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


class OneSideBoundary(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("走一圈回到背面：只有一个面", 26).to_edge(
            UP, buff=0.26))
        s = Surface(mobius, u_range=[0, TAU], v_range=[-0.6, 0.6],
                    resolution=(24, 8), checkerboard_colors=False,
                    fill_color=BLUE_C, fill_opacity=0.55, stroke_width=0)
        # 一条边界线：v = +0.6，绕 u 一整圈
        edge_points = [mobius(u, 0.6) for u in np.linspace(0, TAU, 160)]
        edge = VMobject(color=YELLOW, stroke_width=5)
        edge.set_points_smoothly(edge_points)
        self.add(s, edge)
        self.play(FadeIn(title), run_time=0.6)
        self.begin_ambient_camera_rotation(rate=0.12)

        dot = Dot3D(mobius(0, 0.6), radius=0.13, color=RED)
        path = VMobject().set_points_smoothly(edge_points)
        self.add(dot)
        c0 = cap("edge: v = +0.6, u: 0 -> TAU",
                 "沿边界走一圈，终点落在起点的背面", YELLOW)
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.play(MoveAlongPath(dot, path), run_time=4.0)

        c1 = cap("mobius(TAU, +w) == mobius(0, -w)",
                 "探针验证：上边缘终点 = 下边缘起点", TEAL_C)
        self.hud(c1)
        self.play(FadeOut(c0), run_time=0.3)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(2.0)
        self.stop_ambient_camera_rotation()
