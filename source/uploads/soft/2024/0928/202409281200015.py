# -*- coding: utf-8 -*-
"""c2p 不是极坐标转换：pr2pt / polar_to_point 才做 r,theta -> (x,y)。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


class C2PvsPR2PT(Scene):
    def construct(self):
        title = cn("极坐标点：c2p 会跑偏，pr2pt 才对", 28).to_edge(
            UP, buff=0.3)
        plane = PolarPlane(size=5.4, radius_max=4.0, azimuth_step=8,
                           azimuth_label_font_size=18)
        plane.add_coordinates()
        ok = plane.pr2pt(3, PI / 2)
        bad = plane.c2p(3, PI / 2)
        good_dot = Dot(ok, color=GREEN_C, radius=0.11)
        bad_dot = Dot(bad, color=RED_C, radius=0.11)
        good_line = DashedLine(ORIGIN, ok, color=GREEN_C,
                               stroke_opacity=0.7)
        bad_line = DashedLine(ORIGIN, bad, color=RED_C,
                              stroke_opacity=0.7)
        legend = VGroup(
            mono("plane.pr2pt(3, PI/2)", 16, GREEN_C),
            cn("polar_to_point：r*cos(th), r*sin(th)", 15, GREEN_C),
            mono("plane.c2p(3, PI/2)", 16, RED_C),
            cn("coords_to_point：把 1.57 当成 y 坐标", 15, RED_C),
        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).to_edge(
            DOWN, buff=0.22)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(plane), run_time=1.2)
        self.play(Create(good_line), FadeIn(good_dot), run_time=0.9)
        self.play(Create(bad_line), FadeIn(bad_dot), run_time=0.9)
        self.play(FadeIn(legend), run_time=0.6)
        self.wait(2.6)
