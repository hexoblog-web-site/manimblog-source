# -*- coding: utf-8 -*-
"""run_time：同一段距离，用时不同；一次 play 的总时长取 max。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class RuntimeLadder(Scene):
    def construct(self):
        title = cn("run_time：同样的路，用的时间不同", 28).to_edge(UP, buff=0.32)
        self.play(FadeIn(title), run_time=0.5)

        rows = [(2.0, 0.6, BLUE), (0.6, 1.5, TEAL), (-0.8, 4.0, ORANGE)]
        dots, deco = VGroup(), VGroup()
        for gy in (-4.9, 5.9):
            deco.add(DashedLine([gy, -1.28, 0], [gy, 2.44, 0],
                                stroke_width=2, color=GRAY,
                                dash_length=0.12))
        for y, rt, col in rows:
            line = Line([-4.9, y, 0], [5.9, y, 0], stroke_width=2, color=GRAY_B)
            t0 = Line([-4.9, y - 0.12, 0], [-4.9, y + 0.12, 0],
                      stroke_width=2, color=GRAY_B)
            t1 = Line([5.9, y - 0.12, 0], [5.9, y + 0.12, 0],
                      stroke_width=2, color=GRAY_B)
            lab = mono("run_time = %.1f s" % rt, 20, col)
            lab.next_to([-4.9, y, 0], UP, buff=0.14)
            lab.align_to([-4.56, y, 0], LEFT)
            d = Dot([-4.9, y, 0], radius=0.14, color=col)
            deco.add(line, t0, t1, lab)
            dots.add(d)

        axis_y = -2.55
        ta = Line([-5.9, axis_y, 0], [5.9, axis_y, 0], stroke_width=2,
                  color=GRAY_B)
        deco.add(ta)
        for k in range(5):
            x = -5.9 + k * 2.95
            deco.add(Line([x, axis_y - 0.1, 0], [x, axis_y + 0.1, 0],
                          stroke_width=2, color=GRAY_B))
            deco.add(mono("%ds" % k, 17, GRAY_A).next_to([x, axis_y, 0], DOWN,
                                                         buff=0.16))
        tm = ValueTracker(0)
        cursor = always_redraw(
            lambda: Dot([-5.9 + tm.get_value() / 4.0 * 11.8, axis_y, 0],
                        radius=0.11, color=YELLOW))
        self.add(tm, cursor)
        self.play(FadeIn(deco), FadeIn(dots), run_time=0.6)

        c0 = cap("run_time = 0.6 / 1.5 / 4.0", "三条跑道一样长，参数越大跑得越慢")
        self.play(FadeIn(c0), run_time=0.4)

        anims = [d.animate(run_time=rt).move_to([5.9, y, 0])
                 for d, (y, rt, _) in zip(dots, rows)]
        anims.append(tm.animate(run_time=4.0).set_value(4.0))
        self.play(*anims)
        self.wait(0.5)

        c1 = cap("Scene.play -> max(run_time)",
                 "三个动画同时起跑，最慢的 4.0s 到齐，总时长才是 4.0s", TEAL_C)
        self.play(FadeOut(c0), FadeIn(c1), run_time=0.5)
        self.wait(1.6)
