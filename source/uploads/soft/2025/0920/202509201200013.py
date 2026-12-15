# -*- coding: utf-8 -*-
# 174 例四：LaggedStart 错峰串起多个旋转变色
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> LaggedColorWave

from manim import *


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=18, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=21, color=YELLOW).to_edge(DOWN, buff=0.42)


class RotateAndColor(Animation):
    """旋转的同时做颜色插值。"""

    def __init__(self, mobject, angle=TAU, start_color=BLUE,
                 end_color=RED, about_point=None, **kwargs):
        self.angle = angle
        self.start_color = start_color
        self.end_color = end_color
        self.about_point = about_point
        super().__init__(mobject, **kwargs)

    def interpolate_mobject(self, alpha):
        self.mobject.become(self.starting_mobject)
        center = self.about_point
        if center is None:
            center = self.starting_mobject.get_center()
        self.mobject.rotate(alpha * self.angle, about_point=center)
        col = interpolate_color(self.start_color, self.end_color, alpha)
        self.mobject.set_color(col)


class LaggedColorWave(Scene):
    def construct(self):
        self.add(head("错峰：LaggedStart 串起多个旋转变色",
                      "LaggedStart(*anims, lag_ratio=0.22)"))

        colors = [BLUE, TEAL, GREEN, GOLD, RED]
        squares = VGroup(*[
            Square(side_length=0.95, color=colors[i]).set_fill(colors[i], opacity=0.55)
            .move_to(LEFT * 4.4 + RIGHT * 2.2 * i + DOWN * 0.15)
            for i in range(5)
        ])
        self.play(Create(squares), run_time=1.0)

        anims = [
            RotateAndColor(sq, angle=TAU * 1.125, start_color=colors[i],
                           end_color=colors[(i + 1) % 5], run_time=2.0)
            for i, sq in enumerate(squares)
        ]
        # 每个方块跑的是同一个类，错峰完全交给 lag_ratio
        self.play(LaggedStart(*anims, lag_ratio=0.22), run_time=4.2)
        self.play(FadeIn(foot("同一个类跑五遍：角度靠 1.125 圈错开朝向，颜色各自流向下一个")), run_time=0.5)
        self.wait(1.2)
