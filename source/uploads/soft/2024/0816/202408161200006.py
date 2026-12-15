# -*- coding: utf-8 -*-
"""BackgroundRectangle：底色默认填充 0.75、无边框，buff 只撑大外框。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 20, color), cn(text, 18, color)).arrange(
        DOWN, buff=0.10).to_edge(DOWN, buff=0.30)


def unit(x, color, buff=0.0, fill=1.0, sw=0.0):
    c = Circle(radius=0.78, color=WHITE, stroke_width=3)
    bg = BackgroundRectangle(
        c, color=color, fill_opacity=fill, buff=buff,
        stroke_width=sw, stroke_opacity=1.0 if sw > 0 else 0.0)
    return VGroup(bg, c).move_to([x, 0.55, 0])


class BackgroundRectangleScene(Scene):
    def construct(self):
        title = cn("BackgroundRectangle：给对象垫一块底色", 30)
        title.to_edge(UP, buff=0.35)
        self.play(FadeIn(title), run_time=0.6)

        g1 = unit(-4.35, BLUE_D, buff=0.0, fill=0.75)
        l1 = mono("buff=0, fill=0.75", 17, BLUE_B)
        l1.next_to(g1, DOWN, buff=0.55)
        self.play(FadeIn(g1), FadeIn(l1), run_time=0.9)
        c0 = cap("BackgroundRectangle(c, color=BLUE)",
                 "默认填充 0.75、边框 0，底色和对象一样大", BLUE_B)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.7)
        self.play(FadeOut(c0), run_time=0.3)

        g2 = unit(0.0, TEAL_D, buff=0.35, fill=0.9)
        l2 = mono("buff=0.35", 17, TEAL_B)
        l2.next_to(g2, DOWN, buff=0.55)
        self.play(FadeIn(g2), FadeIn(l2), run_time=0.9)
        c1 = cap("BackgroundRectangle(c, buff=0.35)",
                 "buff 只把外框撑大，被标注对象尺寸不变", TEAL_B)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.7)
        self.play(FadeOut(c1), run_time=0.3)

        g3 = unit(4.35, ORANGE, buff=0.18, fill=0.25, sw=3.0)
        l3 = mono("stroke_width=3", 17, ORANGE)
        l3.next_to(g3, DOWN, buff=0.55)
        self.play(FadeIn(g3), FadeIn(l3), run_time=0.9)
        c2 = cap("stroke_width=3, fill_opacity=0.25",
                 "想要边框就显式给宽度，默认 0 是纯色块", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c2), run_time=0.3)
        c3 = cap("color=None -> config.background_color",
                 "color 不写就取背景色，黑底上完全看不见", GREY_B)
        self.play(FadeIn(c3), run_time=0.5)
        self.wait(1.6)
