# -*- coding: utf-8 -*-
"""108-5 官方示例的 arrange 陷阱与三种写法对照。"""
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=19, c1=YELLOW, c2=GREY_B):
    a = Text(code, font="Consolas", font_size=size, color=c1)
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    return VGroup(a, b).arrange(RIGHT, buff=0.14, aligned_edge=DOWN)


class ArrangeTrap(Scene):
    def construct(self):
        title = Text("官方示例的隐藏陷阱：arrange 被 updater 覆盖",
                     font="STLiti", font_size=30, color=WHITE
                     ).to_edge(UP, buff=0.42)

        x = ValueTracker(0)
        d1, d2 = Dot(color=BLUE, radius=0.12), Dot(color=GREEN, radius=0.12)
        VGroup(d1, d2).arrange(RIGHT, buff=1.6)
        line = Line(d1.get_center(), d2.get_center(), color=RED)
        cap = mix("VGroup(d1,d2).arrange", "初始 -0.8 / +0.8", 19, GREY_B
                  ).move_to([0, 2.2, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(d1, d2), Create(line), FadeIn(cap), run_time=0.8)
        self.wait(0.6)

        d1.add_updater(lambda z: z.set_x(x.get_value() - 1))
        cap2 = mix("d1.set_x(x)", "第一帧就把 -0.8 拉成 -1", 19, YELLOW
                   ).move_to([0, 2.2, 0])
        self.play(Transform(cap, cap2), run_time=0.5)
        self.play(x.animate.set_value(5), run_time=2.2)

        note = Text("arrange 只定初始位置；updater 一开跑就接管",
                    font="STLiti", font_size=20, color=RED_B
                    ).move_to([0, -2.6, 0])
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.2)
