# -*- coding: utf-8 -*-
"""next_to：buff 控制缝隙，aligned_edge 控制贴哪条边。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class NextToBuff(Scene):
    def construct(self):
        title = cn("next_to：缝隙和贴边分开调", 28).to_edge(UP, buff=0.28)
        self.play(FadeIn(title), run_time=0.4)

        rows = []
        for k, (buff, note) in enumerate([(0, "buff=0  紧贴"),
                                          (0.25, "buff=0.25  默认"),
                                          (0.8, "buff=0.8  拉开")]):
            y = 2.1 - k * 1.9
            c = Circle(radius=0.62, color=BLUE).move_to([-4.8, y, 0])
            s = Square(side_length=1.1, color=TEAL).next_to(c, RIGHT, buff=buff)
            lab = cn(note, 20, TEAL_C).move_to([-1.2, y, 0])
            rows += [c, s, lab]

        c0 = cap("next_to(circle, RIGHT, buff=...)",
                 "buff 只改缝隙，方块始终贴在圆的右边")
        self.play(FadeIn(c0), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(m) for m in rows], lag_ratio=0.25),
                  run_time=1.6)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        group = VGroup(*rows)
        self.play(FadeOut(group), run_time=0.5)

        c1 = Circle(radius=1, color=BLUE).move_to([-3.0, 0, 0])
        s1 = Square(side_length=1.2, color=ORANGE)
        s1.next_to(c1, RIGHT, buff=0.25, aligned_edge=UP)
        s2 = Square(side_length=1.2, color=GREEN)
        s2.next_to(c1, RIGHT, buff=1.5, aligned_edge=ORIGIN)
        line = DashedLine([-4.4, 1.0, 0], [1.0, 1.0, 0], color=YELLOW)
        c2 = cap("next_to(..., aligned_edge=UP)",
                 "橙块顶边贴圆顶；绿块默认按中心线对齐")
        self.play(FadeIn(c1), run_time=0.5)
        self.play(FadeIn(c2), run_time=0.3)
        self.play(FadeIn(s1), FadeIn(s2), run_time=0.7)
        self.play(Create(line), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(c2), run_time=0.3)

        c3 = cap("next_to(ref, dir, buff=, aligned_edge=)",
                 "方向说放哪一侧，buff 说留多宽，aligned_edge 说贴哪条边", TEAL_C)
        self.play(FadeIn(c3), run_time=0.4)
        self.wait(2.2)
