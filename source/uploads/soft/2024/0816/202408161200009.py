# -*- coding: utf-8 -*-
"""Cross：交点落在对象中心，stroke_color 管颜色，scale_factor 是相对倍数。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 20, color), cn(text, 18, color)).arrange(
        DOWN, buff=0.10).to_edge(DOWN, buff=0.30)


class CrossMarkScene(Scene):
    def construct(self):
        title = cn("Cross：用交叉线标出对象中心", 30)
        title.to_edge(UP, buff=0.35)
        self.play(FadeIn(title), run_time=0.6)

        circles = VGroup(*[
            Circle(radius=0.72, color=c, stroke_width=6)
            for c in (GREEN, YELLOW, BLUE)])
        circles.arrange(RIGHT, buff=2.1).shift(UP * 0.45)
        self.play(FadeIn(circles), run_time=0.9)

        cr1 = VGroup(*[
            Cross(c, stroke_color=k)
            for c, k in zip(circles, (RED, TEAL_C, PINK))])
        self.play(FadeIn(cr1), run_time=0.9)
        c0 = cap("Cross(c, stroke_color=RED)",
                 "交点自动落在对象中心，颜色走 stroke_color", PINK)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.7)
        self.play(FadeOut(c0), FadeOut(cr1), run_time=0.4)

        cr2 = VGroup(*[
            Cross(c, stroke_color=WHITE, stroke_width=w)
            for c, w in zip(circles, (2, 6, 12))])
        self.play(FadeIn(cr2), run_time=0.9)
        c1 = cap("stroke_width=2 / 6 / 12",
                 "粗细从 2 到 12，标记越粗越抢眼", WHITE)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.7)
        self.play(FadeOut(c1), FadeOut(cr2), run_time=0.4)

        cr3 = VGroup(*[
            Cross(c, stroke_color=ORANGE, stroke_width=6, scale_factor=s)
            for c, s in zip(circles, (0.5, 1.0, 2.0))])
        self.play(FadeIn(cr3), run_time=0.9)
        c2 = cap("scale_factor=0.5 / 1.0 / 2.0",
                 "倍数作用在对象外框上，默认 1.0 正好等宽", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.9)
        self.play(FadeOut(c2), run_time=0.3)
        c3 = cap("Cross(c)  stroke_color=RED",
                 "不传对象也能建，默认颜色是红色，只是画面中央孤零零一个叉", GREY_B)
        self.play(FadeIn(c3), run_time=0.5)
        self.wait(1.6)
