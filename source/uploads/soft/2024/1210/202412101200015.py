# -*- coding: utf-8 -*-
"""108-4 match_points：抄点集不抄样式；官方示例的 arrange 被 updater 覆盖。"""
import os

os.environ["PATH"] = ("D:/manim-tools/TinyTeX/TinyTeX/bin/windows"
                      + os.pathsep + os.environ.get("PATH", ""))

from manim import *  # noqa: E402


def mix(code, cn, size=19, c1=YELLOW, c2=GREY_B):
    a = Text(code, font="Consolas", font_size=size, color=c1)
    b = Text(cn, font="STLiti", font_size=size, color=c2)
    return VGroup(a, b).arrange(RIGHT, buff=0.14, aligned_edge=DOWN)


class MatchPointsDemo(Scene):
    def construct(self):
        title = Text("match_points：只抄点集，不抄样式", font="STLiti",
                     font_size=32, color=WHITE).to_edge(UP, buff=0.42)

        a = Line(LEFT * 3 + DOWN * 1.5, RIGHT * 1 + DOWN * 1.5,
                 color=RED, stroke_width=10)
        b = Line(LEFT * 1 + UP * 1.5, RIGHT * 3 + UP * 1.5,
                 color=BLUE, stroke_width=3)

        cap1 = mix("a.match_points(b)", "端点换了，红色和粗线都保留",
                   19, RED_B).move_to([0, -1.7, 0])
        cap2 = mix("zip(get_family())", "逐子对象复制 points，样式不动",
                   19, GREY_B).move_to([0, -2.3, 0])
        cap3 = Text("源码：sm1.points = np.array(sm2.points)",
                    font="Consolas", font_size=18, color=TEAL
                    ).move_to([0, -2.9, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(a), Create(b), run_time=0.9)
        self.play(FadeIn(cap1, cap2, cap3), run_time=0.6)
        self.play(a.animate.match_points(b), run_time=1.6)
        self.wait(1.2)
