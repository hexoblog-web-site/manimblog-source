# -*- coding: utf-8 -*-
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=22, c1=YELLOW, c2=GREY_B):
    """ASCII 用 Consolas、中文用 STLiti，同基线排列。"""
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    if not code:
        return b
    a = Text(code, font="Consolas", font_size=size, color=c1)
    return VGroup(a, b).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)


class NumberPlaneRatio(Scene):
    """显示尺寸相同、坐标范围不同，单位长度就不相等。"""

    def construct(self):
        title = Text("不同比例的坐标轴", font="STLiti", font_size=34)
        title.to_edge(UP, buff=0.45)
        p1 = NumberPlane(x_range=[-7, 7, 1], y_range=[-3, 3, 1],
                         x_length=4.5, y_length=4.5)
        p2 = NumberPlane(x_range=[-3, 3, 1], y_range=[-7, 7, 1],
                         x_length=4.5, y_length=4.5)
        c1 = mix("x_unit %.2f" % p1.get_x_unit_size(), "横向被压扁", 20, YELLOW)
        c2 = mix("y_unit %.2f" % p2.get_y_unit_size(), "纵向被压扁", 20, YELLOW)
        caps = VGroup(c1, c2)
        planes = VGroup(p1, p2).arrange(RIGHT, buff=1.2).shift(DOWN * 0.3)
        for c, p in zip(caps, planes):
            c.next_to(p, UP, buff=0.25)
        self.play(FadeIn(title), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(p) for p in planes],
                              lag_ratio=0.3, run_time=1.8))
        self.play(LaggedStart(*[FadeIn(c) for c in caps],
                              lag_ratio=0.2, run_time=1.0))
        gap = p1.get_y_unit_size() / p1.get_x_unit_size()
        note = mix("x_unit / y_unit", "同一张图内相差 %.1f 倍" % gap, 20, GREY_B)
        note.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(note), run_time=0.7)
        self.wait(2.8)
