# -*- coding: utf-8 -*-
"""坐标系对齐：直接描点与 axes.c2p 换算后的顶点，位置并不相同。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class AxesAlign(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=1 * DEGREES, theta=-90 * DEGREES)
        title = self.hud(cn("坐标系对齐：描点坐标与刻度坐标", 26).to_edge(
            UP, buff=0.26))
        self.play(FadeIn(title), run_time=0.5)
        ax1 = Axes(x_range=[-3, 3, 1], y_range=[-2, 3, 1],
                   x_length=5, y_length=5,
                   axis_config={"color": GRAY}).shift(LEFT * 3.4)
        ax2 = Axes(x_range=[-3, 3, 1], y_range=[-2, 3, 1],
                   x_length=5, y_length=5,
                   axis_config={"color": GRAY}).shift(RIGHT * 3.4)
        self.play(Create(ax1), Create(ax2), run_time=1.2)
        raw = Polygon([-2, -1, 0], [2, -1, 0], [-2, 2, 0],
                      color=ORANGE, fill_opacity=0.15).shift(LEFT * 3.4)
        conv = Polygon(ax2.c2p(-2, -1), ax2.c2p(2, -1), ax2.c2p(-2, 2),
                       color=TEAL, fill_opacity=0.15).shift(RIGHT * 3.4)
        self.play(Create(raw), run_time=1.0)
        c0 = cap("A = [-2, -1, 0]  # screen coords",
                 "左边直接给列表，顶点不落在坐标轴刻度交点上")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        self.play(Create(conv), run_time=1.0)
        c1 = cap("A = axes.c2p(-2, -1)  # data coords",
                 "右边用 c2p 换算，顶点正好落在刻度 (-2,-1) 处", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c1), run_time=0.3)
        c2 = cap("c2p = coords_to_point",
                 "描点用屏幕坐标，刻度是数据坐标，必须换算", TEAL_C)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(2.0)
