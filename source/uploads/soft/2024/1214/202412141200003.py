# -*- coding: utf-8 -*-
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=22, c1=YELLOW, c2=GREY_B):
    """ASCII 用 Consolas、中文用 STLiti，同基线排列。code 必须是纯 ASCII。"""
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    if not code:
        return b
    a = Text(code, font="Consolas", font_size=size, color=c1)
    return VGroup(a, b).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)


class NumberLineBasic(Scene):
    """数轴由线、刻度、数值三部分组成；数值与箭头默认都是关的。"""

    def construct(self):
        title = Text("默认没有箭头，也没有数值", font="STLiti",
                     font_size=34).to_edge(UP, buff=0.45)
        rows = VGroup()
        specs = [
            ("x_range=[-5,5,1]", "默认：只有线和刻度",
             dict(x_range=[-5, 5, 1], length=9)),
            ("include_tip=True", "打开箭头，再打开数值",
             dict(x_range=[-5, 5, 1], length=9, include_tip=True,
                  include_numbers=True, font_size=26)),
            ("tip_shape=StealthTip", "箭头形状换一种",
             dict(x_range=[-5, 5, 1], length=9, include_tip=True,
                  include_numbers=True, font_size=26,
                  tip_shape=StealthTip)),
        ]
        for code, cn, kw in specs:
            line = NumberLine(**kw)
            cap = mix(code, cn, 21)
            rows.add(VGroup(cap, line).arrange(DOWN, buff=0.12,
                                               aligned_edge=LEFT))
        rows.arrange(DOWN, buff=0.82).move_to(DOWN * 0.32)
        note = mix("include_tip / include_numbers", "默认都是 False",
                   21, YELLOW).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(title), run_time=0.6)
        for row in rows:
            self.play(FadeIn(row[0]), Create(row[1]), run_time=0.85)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.4)
