# -*- coding: utf-8 -*-
"""支0：直线上按比例取点——alpha 就是弧长占比，线性映射。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class LineProportion(Scene):
    def construct(self):
        title = cn("直线：alpha 就是路径上的比例", 26).to_edge(UP, buff=0.26)
        line = Line(LEFT * 4, RIGHT * 4, color=BLUE_C)
        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(line), run_time=1.2)
        c0 = cap("line = Line(LEFT*4, RIGHT*4)",
                 "起点 -4，终点 +4，总长 8")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.2)

        dot = Dot(color=YELLOW_C).move_to(line.get_start())
        self.play(FadeIn(dot), run_time=0.4)
        lbl = VGroup()
        for alpha in (0.25, 0.5, 0.75, 1.0):
            target = line.point_from_proportion(alpha)
            self.play(dot.animate.move_to(target), run_time=0.6)
            mark = VGroup(
                Dot(target, color=YELLOW_C, radius=0.05),
                mono(f"{alpha:.2f}", 16, WHITE).next_to(target, UP, buff=0.18)
            )
            lbl.add(mark)
            self.play(FadeIn(mark), run_time=0.3)
            self.wait(0.7)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("point_from_proportion(0.5)",
                 "返回 [0,0,0]，正好是线的中点", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
