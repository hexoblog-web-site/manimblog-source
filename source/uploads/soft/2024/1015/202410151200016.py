# -*- coding: utf-8 -*-
"""get_lines_to_point：返回从原点到指定点的两条辅助线，不是网格。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class GuideLines(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=1 * DEGREES, theta=-90 * DEGREES)
        title = self.hud(cn("get_lines_to_point 画的是什么", 26).to_edge(
            UP, buff=0.26))
        axes = Axes(x_range=[-4, 4, 1], y_range=[-3, 3, 1],
                    x_length=9, y_length=6,
                    axis_config={"color": GRAY})
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(axes), run_time=1.2)
        p1 = axes.c2p(-2, 2)
        p2 = axes.c2p(3, -1)
        dot1 = Dot(p1, color=YELLOW, radius=0.07)
        dot2 = Dot(p2, color=TEAL, radius=0.07)
        g1 = axes.get_lines_to_point(p1)
        g2 = axes.get_lines_to_point(p2)
        self.play(Create(g1), FadeIn(dot1), run_time=1.0)
        c0 = cap("axes.get_lines_to_point(axes.c2p(-2, 2))",
                 "只生成 2 条线：从原点连到目标点的横向与纵向辅助线")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c0), run_time=0.3)
        self.play(Create(g2), FadeIn(dot2), run_time=1.0)
        c1 = cap("type(lines).__name__ == 'VGroup'  # len = 2",
                 "实测返回 VGroup，含 2 条线；它不是整张网格", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c1), run_time=0.3)
        self.play(FadeOut(g1, g2, dot1, dot2), run_time=0.6)
        c2 = cap("traced from ORIGIN, not GRID",
                 "想画整张网格请用 NumberPlane，别把这个当网格", TEAL_C)
        self.hud(c2)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(2.0)
