# -*- coding: utf-8 -*-
"""108-1 官方示例忠实重做：两点各挂 updater，红线用 match_points 跟随。"""
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=20, c1=YELLOW, c2=GREY_B):
    a = Text(code, font="Consolas", font_size=size, color=c1)
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    return VGroup(a, b).arrange(RIGHT, buff=0.16, aligned_edge=DOWN)


class FollowBasics(Scene):
    def construct(self):
        title = Text("两点连线：派生对象跟着源对象变", font="STLiti",
                     font_size=32, color=WHITE).to_edge(UP, buff=0.42)

        x, y = ValueTracker(0), ValueTracker(0)
        d1 = Dot(color=BLUE, radius=0.13).shift(LEFT * 3)
        d2 = Dot(color=GREEN, radius=0.13).shift(RIGHT * 3)
        line = Line(d1.get_center(), d2.get_center(), color=RED)

        d1.add_updater(lambda z: z.set_x(x.get_value()))
        d2.add_updater(lambda z: z.set_y(y.get_value()))
        line.add_updater(
            lambda z: z.match_points(
                Line(d1.get_center(), d2.get_center())))

        note = mix("match_points(Line(d1,d2))", "每帧重建临时线，把点集抄过来",
                   19, RED_B).to_edge(DOWN, buff=0.42)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(d1, d2), Create(line), run_time=0.8)
        self.play(FadeIn(note), run_time=0.5)
        self.play(x.animate.set_value(4.5), run_time=2.4)
        self.play(y.animate.set_value(2.6), run_time=2.2)
        self.wait(1.2)
