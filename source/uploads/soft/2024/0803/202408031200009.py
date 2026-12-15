# -*- coding: utf-8 -*-
"""支1：alpha 越界直接 ValueError——源码第一行就是边界检查。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class AlphaBounds(Scene):
    def construct(self):
        title = cn("alpha 必须在 [0, 1]，越界直接抛错", 26).to_edge(
            UP, buff=0.26)
        line = Line(LEFT * 4, RIGHT * 4, color=BLUE_C)
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(line), run_time=1.1)

        # 合法区间高亮
        zone = Rectangle(width=8, height=0.5, color=GREEN_C,
                         fill_opacity=0.15).move_to(ORIGIN)
        self.play(FadeIn(zone), run_time=0.6)
        marks = VGroup()
        for i, a in enumerate((0, 0.25, 0.5, 0.75, 1)):
            x = -4 + 8 * a
            m = VGroup(Dot([x, 0, 0], color=GREEN_C, radius=0.06),
                       mono(f"{a:g}", 15, WHITE).next_to([x, 0, 0],
                                                         DOWN, buff=0.18))
            marks.add(m)
        self.play(FadeIn(marks), run_time=0.6)
        c0 = cap("0 <= alpha <= 1",
                 "源码第一行：if alpha < 0 or alpha > 1: raise", GREEN_C)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)

        # 越界示例
        for bad in (-0.25, 1.25):
            x = -4 + 8 * bad
            cross = Cross(Dot([x, 0, 0], color=RED_C), color=RED_C)
            lbl = mono(f"alpha={bad:g}", 17, RED_C).next_to(
                [x, 0, 0], UP, buff=0.3)
            self.play(FadeIn(cross), FadeIn(lbl), run_time=0.5)
            c1 = cap(f"point_from_proportion({bad:g})",
                     "ValueError: Alpha not between 0 and 1", RED_C)
            self.play(FadeIn(c1), run_time=0.5)
            self.wait(1.5)
            self.play(FadeOut(c1), run_time=0.3)
        self.wait(0.8)
