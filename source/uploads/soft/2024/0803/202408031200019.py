# -*- coding: utf-8 -*-
"""支4：原稿坑——改 points 不会改颜色；get_points() 已废弃。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class PointsAndColors(Scene):
    def construct(self):
        title = cn("改点集 ≠ 改样式：颜色与点集是两回事", 26).to_edge(
            UP, buff=0.26)
        line = Line(LEFT * 3 + DOWN, RIGHT * 3 + DOWN,
                    color=YELLOW_C, stroke_width=8)
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(line), run_time=1.1)
        c0 = cap("line = Line(..., color=YELLOW)",
                 "黄色来自构造参数，存在颜色属性里", YELLOW_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.3)
        self.play(FadeOut(c0), run_time=0.3)

        # 改点集：把同样的线整体上移，颜色不变
        new_pts = line.points.copy()
        new_pts[:, 1] += 2.0
        lifted = Line(LEFT * 3, RIGHT * 3, color=YELLOW_C, stroke_width=8)
        lifted.set_points(new_pts)
        self.play(ReplacementTransform(line, lifted), run_time=1.0)
        c1 = cap("line.set_points(new_points)",
                 "点变了 → 形状上移；颜色依旧是黄", RED_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(c1), run_time=0.3)

        # init_colors 也不改变颜色
        lifted.init_colors()
        c2 = cap("line.init_colors()",
                 "原稿说会刷新样式——实测颜色没变，此说法不成立", RED_C)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.7)
        self.play(FadeOut(c2), run_time=0.3)

        c3 = cap("get_points()  # DeprecationWarning",
                 "0.22.1 已废弃，直接访问 .points", TEAL_C)
        self.play(FadeIn(c3), run_time=0.5)
        self.wait(1.5)
