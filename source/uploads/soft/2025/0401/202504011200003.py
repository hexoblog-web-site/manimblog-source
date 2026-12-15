# -*- coding: utf-8 -*-
"""产物路径由模块名、画质、场景名三段拼成。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class OutputTree(Scene):
    def construct(self):
        title = cn("产物路径是三段拼出来的", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        rows = [("media/", GREY_A, 0), ("videos/", GREY_A, 1),
                ("scenes/", "#9BE7B0", 2), ("480p15/", "#9BE7B0", 3),
                ("Alpha.mp4", TEAL, 4), ("Mike.mp4", ORANGE, 4),
                ("Zeta.mp4", PINK, 4)]
        lines = VGroup()
        for j, (txt, col, ind) in enumerate(rows):
            x = -5.2 + ind * 0.62
            y = 2.0 - j * 0.66
            lines.add(mono(txt, 28, col).move_to(np.array([x, y, 0]),
                                                 aligned_edge=LEFT))
        lines.shift(RIGHT * 1.5 + DOWN * 0.15)
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.1) for l in lines],
                              lag_ratio=0.15), run_time=2.0)
        self.wait(0.4)

        specs = [(cn("模块名", 21, "#9BE7B0"), 2), (cn("画质", 21, "#9BE7B0"), 3),
                 (cn("场景名", 21, TEAL), 4)]
        tags = VGroup()
        arrows = VGroup()
        for txt, idx in specs:
            txt.next_to(lines[idx], RIGHT, buff=0.95)
            tags.add(txt)
            arrows.add(Arrow(lines[idx].get_right(), txt.get_left(),
                             buff=0.12, color=GREY_B, stroke_width=2.2))
        self.play(FadeIn(tags[0]), GrowArrow(arrows[0]), run_time=0.7)
        self.play(FadeIn(tags[1]), GrowArrow(arrows[1]), run_time=0.7)
        self.play(FadeIn(tags[2]), GrowArrow(arrows[2]), run_time=0.7)
        self.wait(0.6)

        c1 = cap("-qh -a", "换画质只是把 480p15 换成 1080p60，文件名不动")
        self.play(FadeIn(c1), run_time=0.4)
        self.wait(1.4)

        c2 = cap("media/images/scenes/Alpha.png", "场景里没有动画时，只写一张静帧 PNG")
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.5)
        self.wait(1.8)
