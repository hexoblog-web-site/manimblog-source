# -*- coding: utf-8 -*-
"""there_and_back：4 秒内上去再原样回来，和 linear 停在终点作对照。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class BackAndForth(Scene):
    def construct(self):
        title = cn("there_and_back：冲上去，再原样退回", 28).to_edge(UP, buff=0.32)
        self.play(FadeIn(title), run_time=0.5)

        y0, y1 = -2.05, 1.15
        base = Line([-4.3, y0, 0], [4.3, y0, 0], stroke_width=2, color=GRAY_B)
        cols = [(-2.5, "there_and_back", TEAL, there_and_back),
                (2.5, "linear", BLUE, linear)]
        deco = VGroup(base)
        dots = VGroup()
        for x, name, col, fn in cols:
            rail = Line([x, y0, 0], [x, y1 + 0.12, 0], stroke_width=1.5,
                        color=GRAY, stroke_opacity=0.55)
            top = DashedLine([x - 0.85, y1, 0], [x + 0.85, y1, 0],
                             stroke_width=2.5, color=col, stroke_opacity=0.7,
                             dash_length=0.1)
            lab = mono(name, 19, col).move_to([x, 2.35, 0])
            ghost = Dot([x, y1, 0], radius=0.16, color=col, fill_opacity=0.25)
            deco.add(rail, top, lab, ghost)
            dots.add(Dot([x, y0, 0], radius=0.16, color=col))
        self.play(FadeIn(deco), FadeIn(dots), run_time=0.6)

        c0 = cap("self.play(d.animate(run_time=4, rate_func=there_and_back))",
                 "四秒里前两秒冲顶、后两秒退回；右边 linear 同样四秒")
        self.play(FadeIn(c0), run_time=0.4)
        self.play(*[d.animate(run_time=4.0, rate_func=fn).shift(UP * (y1 - y0))
                    for d, (_, _, _, fn) in zip(dots, cols)])
        self.wait(0.6)

        c1 = cap("there_and_back(1.0) = 0",
                 "左边回到起点，右边停在终点：同样的 run_time，终点由曲线决定",
                 TEAL_C)
        self.play(FadeOut(c0), FadeIn(c1), run_time=0.5)
        self.wait(1.8)
