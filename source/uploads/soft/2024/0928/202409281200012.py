# -*- coding: utf-8 -*-
"""背景线与淡化线配色：background_line_style / faded_line_style / faded_line_ratio。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PlaneStyles(Scene):
    def construct(self):
        title = cn("网格配色：背景线与淡化线", 30).to_edge(UP, buff=0.3)
        specs = [
            ("默认 蓝色", {}),
            ("红线 / 灰淡化线", dict(
                background_line_style=dict(stroke_color=RED, stroke_width=3,
                                           stroke_opacity=0.6),
                faded_line_style=dict(stroke_color=GREY, stroke_width=2,
                                      stroke_opacity=0.35),
                faded_line_ratio=2)),
            ("绿线 / 青淡化线", dict(
                background_line_style=dict(stroke_color=GREEN, stroke_width=3,
                                           stroke_opacity=0.8),
                faded_line_style=dict(stroke_color=TEAL, stroke_width=2,
                                      stroke_opacity=0.6),
                faded_line_ratio=2)),
        ]
        planes, caps = VGroup(), VGroup()
        for label, kw in specs:
            planes.add(PolarPlane(size=3.6, radius_max=4.0, **kw))
            caps.add(cn(label, 17, WHITE))
        planes.arrange(RIGHT, buff=0.6).shift(DOWN * 0.35)
        for c, p in zip(caps, planes):
            c.next_to(p, UP, buff=0.25)
        self.play(FadeIn(title), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(p) for p in planes],
                              lag_ratio=0.25, run_time=1.8))
        self.play(LaggedStart(*[FadeIn(c) for c in caps],
                              lag_ratio=0.2, run_time=0.9))
        c0 = cap("stroke_color / stroke_width / stroke_opacity",
                 "faded_line_ratio 决定主网格间夹几条淡化线", TEAL_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.6)
