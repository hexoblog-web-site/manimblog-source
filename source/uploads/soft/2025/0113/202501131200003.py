# -*- coding: utf-8 -*-
"""quadrant 不是坐标系象限：两个符号决定各线取正向还是反向的端点。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class QuadrantMeaning(Scene):
    def construct(self):
        title = cn("quadrant 是方向符号，不是坐标象限", 26).to_edge(
            UP, buff=0.26)
        line = Line(LEFT * 2, RIGHT * 2, color=BLUE_C)
        point = UP * 1.5
        foot = line.get_projection(point)
        perp = DashedLine(point, foot, color=RED, stroke_width=4)
        self.play(FadeIn(title), run_time=0.6)
        self.play(Create(line), Create(perp), run_time=1.0)

        # 四个 quadrant 各给不同 length，避免标记叠成一个小方块
        specs = [((1, 1), YELLOW, 0.34), ((-1, 1), TEAL_C, 0.5),
                 ((-1, -1), ORANGE, 0.66), ((1, -1), GREEN, 0.82)]
        ras = VGroup()
        for q, col, length in specs:
            ras.add(RightAngle(line, perp, length=length, quadrant=q,
                               color=col, stroke_width=3))
        self.play(*[Create(ra) for ra in ras], run_time=1.4)
        self.wait(0.6)

        c0 = cap("quadrant[0]: line1 end(+1) / start(-1)",
                 "第一个符号：直角标记贴 line1 的哪一端", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("quadrant[1]: line2 end(+1) / start(-1)",
                 "第二个符号：贴 line2 的哪一端，四个角任选", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.8)
