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


class NumberLineMapping(Scene):
    """n2p 数值换坐标、p2n 坐标换数值，两者互逆。"""

    def construct(self):
        title = Text("n2p / p2n：数值与屏幕坐标互转", font="STLiti",
                     font_size=34).to_edge(UP, buff=0.45)
        line = NumberLine(x_range=[-6, 6, 1], length=10, include_numbers=True,
                          font_size=24).shift(UP * 0.2)
        tracker = ValueTracker(-5)
        self.add(tracker)
        dot = always_redraw(
            lambda: Dot(line.n2p(tracker.get_value()), color=YELLOW,
                        radius=0.14))
        back = always_redraw(
            lambda: Text("p2n = %.1f" % line.p2n(line.n2p(tracker.get_value())),
                         font="Consolas", font_size=27, color=TEAL
                         ).next_to(line, UP, buff=0.5).set_x(
                             line.n2p(tracker.get_value())[0]))
        xy = always_redraw(
            lambda: Text("n2p = (%.2f, 0)" % line.n2p(tracker.get_value())[0],
                         font="Consolas", font_size=25, color=BLUE
                         ).next_to(dot, DOWN, buff=0.45).set_x(
                             line.n2p(tracker.get_value())[0]))
        geo = mix("10 / 12", "屏幕每格 %.3f 个单位，不是 1"
                  % line.get_unit_size(), 21, GREY_B).move_to(DOWN * 2.2)
        note = mix("n2p(v)", "数值换坐标，p2n 是它的逆运算",
                   21, YELLOW).to_edge(DOWN, buff=0.44)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(line), run_time=1.0)
        self.add(dot, back, xy)
        self.play(tracker.animate.set_value(5), run_time=3.2)
        self.play(FadeIn(geo), FadeIn(note), run_time=0.8)
        self.wait(1.8)
