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


class NumberLineTicks(Scene):
    """tick_size 管长度，elongated 管加长，exclude_origin_tick 抽掉 0 刻度。"""

    def construct(self):
        title = Text("刻度的四个开关", font="STLiti",
                     font_size=34).to_edge(UP, buff=0.45)
        rows = VGroup()
        specs = [
            ("tick_size=0.1", dict(x_range=[-3, 3, 1], length=8)),
            ("tick_size=0.3", dict(x_range=[-3, 3, 1], length=8,
                                   tick_size=0.3)),
            ("elongated=[-2,0,2]", dict(x_range=[-3, 3, 1], length=8,
                                        numbers_with_elongated_ticks=[-2, 0, 2],
                                        longer_tick_multiple=4)),
            ("exclude_origin_tick", dict(x_range=[-3, 3, 1], length=8,
                                         exclude_origin_tick=True)),
        ]
        for code, kw in specs:
            line = NumberLine(**kw)
            cap = mix(code, "共 %d 条刻度" % len(line.ticks), 20)
            rows.add(VGroup(cap, line).arrange(DOWN, buff=0.08,
                                               aligned_edge=LEFT))
        rows.arrange(DOWN, buff=0.58).move_to(DOWN * 0.24)
        note = mix("longer_tick_multiple", "把指定刻度拉长到 4 倍",
                   21, YELLOW).to_edge(DOWN, buff=0.44)
        self.play(FadeIn(title), run_time=0.6)
        for row in rows:
            self.play(FadeIn(row[0]), Create(row[1]), run_time=0.75)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.2)
