# -*- coding: utf-8 -*-
"""azimuth_units 三种单位并排：degrees / PI radians / gradians。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class AzimuthUnits(Scene):
    def construct(self):
        title = cn("azimuth_units：整圈角度怎么标", 30).to_edge(UP, buff=0.3)
        specs = [
            ("degrees   azimuth_step=12",
             dict(azimuth_units="degrees", azimuth_step=12)),
            ("PI radians azimuth_step=10",
             dict(azimuth_units="PI radians", azimuth_step=10)),
            ("gradians   azimuth_step=20",
             dict(azimuth_units="gradians", azimuth_step=20)),
        ]
        planes, caps = VGroup(), VGroup()
        for label, kw in specs:
            p = PolarPlane(size=3.6, radius_max=4.0,
                           azimuth_label_font_size=15, **kw)
            p.add_coordinates()
            planes.add(p)
            caps.add(mono(label, 15, YELLOW))
        planes.arrange(RIGHT, buff=0.6).shift(DOWN * 0.35)
        for c, p in zip(caps, planes):
            c.next_to(p, UP, buff=0.25)
        self.play(FadeIn(title), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(p) for p in planes],
                              lag_ratio=0.25, run_time=1.8))
        self.play(LaggedStart(*[FadeIn(c) for c in caps],
                              lag_ratio=0.2, run_time=0.9))
        c0 = cap("step=None -> PI/TAU 20 | degrees 36 | gradians 40",
                 "azimuth_step 省略时按单位自动取值", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.6)
