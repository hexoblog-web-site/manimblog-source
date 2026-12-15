# -*- coding: utf-8 -*-
"""019-S0：color 改整体——同时改 fill 与 stroke 两层。0.22.1 实测。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


def cn(txt, size=17, color=WHITE):
    return Text(txt, font=CN, font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font=MONO, font_size=size, color=color)


def cap(cn_txt, en_txt, color=YELLOW, size=15):
    return VGroup(mono(en_txt, size, color), cn(cn_txt, size, color)).arrange(
        RIGHT, buff=0.12)


class StrokeColorOverall(Scene):
    """color 同时改填充色与描边色；Circle 默认色 RED，fill_opacity=0 时填充仍不可见。"""

    def construct(self):
        title = VGroup(
            cn("整体着色：", 28, BLUE_B),
            mono("color", 24, BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 三只圆：默认 RED / GREEN / BLUE；给 fill_opacity 让两层都看得见
        c1 = Circle(radius=0.92, fill_opacity=0.5).move_to(LEFT * 4.3 + UP * 0.75)
        c2 = Circle(radius=0.92, color=GREEN, fill_opacity=0.5).move_to(UP * 0.75)
        c3 = Circle(radius=0.92, color=BLUE, fill_opacity=0.5).move_to(RIGHT * 4.3 + UP * 0.75)
        self.play(FadeIn(title), *[FadeIn(c) for c in (c1, c2, c3)], run_time=1.0)

        labels = VGroup(
            cap("默认 #FC6255", "color=RED", GREY_B, 14).next_to(c1, DOWN, buff=0.3),
            cap("两层同时变绿", "color=GREEN", GREEN_B, 14).next_to(c2, DOWN, buff=0.3),
            cap("两层同时变蓝", "color=BLUE", BLUE_B, 14).next_to(c3, DOWN, buff=0.3),
        )
        self.play(FadeIn(labels), run_time=0.5)

        proof = VGroup(
            mono("color=GREEN -> fill=#83C167, stroke=#83C167", 15, GOLD),
            cn("实测：color 一次改两层，透明度不动", 15, GOLD),
        ).arrange(DOWN, buff=0.12).move_to(DOWN * 1.7)
        self.play(FadeIn(proof), run_time=0.6)

        # 关键坑：默认 fill_opacity=0，只写 color 仍是空心圈
        hint = VGroup(
            cn("默认 ", 14, YELLOW),
            mono("fill_opacity=0", 14, YELLOW),
            cn("，只写 color 看到的仍是一圈线", 14, YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.75)
        self.play(FadeIn(hint), run_time=0.5)
        self.wait(1.6)
