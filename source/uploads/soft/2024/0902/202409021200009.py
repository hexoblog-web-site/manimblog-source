# -*- coding: utf-8 -*-
"""rate_func：同样的 run_time，四种速度曲线走法不同，再画成曲线对照。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class RateFuncRace(Scene):
    def construct(self):
        title = cn("rate_func：路程一样，走法不同", 28).to_edge(UP, buff=0.32)
        self.play(FadeIn(title), run_time=0.5)

        rows = [(1.95, "smooth", smooth, BLUE),
                (0.75, "linear", linear, TEAL),
                (-0.45, "rush_into", rush_into, ORANGE),
                (-1.65, "there_and_back", there_and_back, PINK)]
        dots, deco = VGroup(), VGroup()
        for y, name, fn, col in rows:
            line = Line([-4.9, y, 0], [5.9, y, 0], stroke_width=2, color=GRAY_B)
            t0 = Line([-4.9, y - 0.12, 0], [-4.9, y + 0.12, 0],
                      stroke_width=2, color=GRAY_B)
            t1 = Line([5.9, y - 0.12, 0], [5.9, y + 0.12, 0],
                      stroke_width=2, color=GRAY_B)
            lab = mono(name, 20, col)
            lab.next_to([-4.9, y, 0], UP, buff=0.14)
            lab.align_to([-4.56, y, 0], LEFT)
            d = Dot([-4.9, y, 0], radius=0.13, color=col)
            deco.add(line, t0, t1, lab)
            dots.add(d)
        phase1 = VGroup(deco, dots)
        self.play(FadeIn(deco), FadeIn(dots), run_time=0.6)

        c0 = cap("self.play(..., rate_func=smooth, run_time=3)",
                 "四条轨道 run_time 都是 3 秒，只有速度曲线不同")
        self.play(FadeIn(c0), run_time=0.4)
        self.play(*[d.animate(run_time=3.0, rate_func=fn).move_to([5.9, y, 0])
                    for d, (y, _, fn, _) in zip(dots, rows)])
        self.wait(0.4)

        ax = Axes(x_range=[0, 1, 0.25], y_range=[0, 1, 0.25],
                  x_length=5.2, y_length=3.1, tips=False,
                  axis_config={"color": GRAY_B, "stroke_width": 2})
        ax.move_to([-3.35, -0.45, 0])
        xlab = mono("t", 22, GRAY_A).next_to(ax.x_axis.get_end(), DOWN, buff=0.26)
        ylab = mono("progress", 20, GRAY_A).rotate(PI / 2)
        ylab.next_to(ax.y_axis, LEFT, buff=0.22)
        self.play(FadeOut(phase1), FadeOut(c0), FadeIn(ax), FadeIn(xlab),
                  FadeIn(ylab), run_time=0.7)

        curves = VGroup()
        for k, (_, name, fn, col) in enumerate(rows):
            cv = ParametricFunction(lambda u, f=fn: ax.c2p(u, f(u)),
                                    t_range=[0, 1, 0.01], color=col,
                                    stroke_width=3.2)
            curves.add(cv)
            y = 1.15 - k * 0.72
            sample = Line([0.55, y, 0], [1.2, y, 0], color=col,
                          stroke_width=4)
            tag = mono(name, 20, col).next_to(sample, RIGHT, buff=0.22)
            curves.add(sample, tag)
        self.play(*[Create(m) for m in curves], run_time=1.4)

        c1 = cap("smooth(0.25) = 0.070",
                 "smooth 是 sigmoid 归一化；常见 smoothstep 到这里已走 0.156", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
