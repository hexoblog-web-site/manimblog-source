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


class NumberLineNumbers(Scene):
    """include_numbers 是总开关，include / exclude 是两张白名单。"""

    def construct(self):
        title = Text("数值：总开关、白名单、小数位数", font="STLiti",
                     font_size=34).to_edge(UP, buff=0.45)
        rows = VGroup()
        specs = [
            ("include_numbers=True",
             dict(x_range=[-4, 4, 1], length=9, include_numbers=True,
                  font_size=24), "全部显示"),
            ("numbers_to_include=[-4,0,4]",
             dict(x_range=[-4, 4, 1], length=9, numbers_to_include=[-4, 0, 4],
                  font_size=24), "只留三个"),
            ("numbers_to_exclude=[-3,-1,1,3]",
             dict(x_range=[-4, 4, 1], length=9, include_numbers=True,
                  numbers_to_exclude=[-3, -1, 1, 3], font_size=24),
             "去掉四个"),
            ("num_decimal_places=2",
             dict(x_range=[-2, 2, 0.5], length=9, include_numbers=True,
                  decimal_number_config={"num_decimal_places": 2},
                  font_size=20), "补成两位小数"),
        ]
        for code, kw, cn in specs:
            line = NumberLine(**kw)
            cap = mix(code, cn, 19)
            rows.add(VGroup(cap, line).arrange(DOWN, buff=0.06,
                                               aligned_edge=LEFT))
        rows.arrange(DOWN, buff=0.44).move_to(DOWN * 0.18)
        note = mix("num_decimal_places", "默认按 step 的位数自动推",
                   21, YELLOW).to_edge(DOWN, buff=0.42)
        self.play(FadeIn(title), run_time=0.6)
        for row in rows:
            self.play(FadeIn(row[0]), Create(row[1]), run_time=0.75)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.4)
