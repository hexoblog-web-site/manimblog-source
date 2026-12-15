# -*- coding: utf-8 -*-
"""SurroundingRectangle：默认 buff=0.1、corner_radius=0，参数可收多个对象。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 20, color), cn(text, 18, color)).arrange(
        DOWN, buff=0.10).to_edge(DOWN, buff=0.30)


class SurroundRectScene(Scene):
    def construct(self):
        title = cn("SurroundingRectangle：矩形框怎么贴合对象", 28)
        title.to_edge(UP, buff=0.32)
        self.play(FadeIn(title), run_time=0.6)

        t = Text("shape = match", font="Consolas", font_size=56, color=WHITE)
        t.move_to(UP * 0.6)
        self.play(FadeIn(t), run_time=0.8)
        r0 = SurroundingRectangle(t, color=YELLOW)
        self.play(Create(r0), run_time=0.9)
        c0 = cap("SurroundingRectangle(t, color=YELLOW)",
                 "默认 buff=0.1 留一点空隙，corner_radius=0 是直角")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.7)
        self.play(FadeOut(c0), run_time=0.3)

        r1 = SurroundingRectangle(t, color=TEAL, corner_radius=0.35)
        self.play(FadeOut(r0), Create(r1), run_time=1.0)
        c1 = cap("SurroundingRectangle(t, corner_radius=0.35)",
                 "圆角靠 corner_radius，0.35 已足够柔和", TEAL)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.7)
        self.play(FadeOut(c1), run_time=0.3)

        r2 = SurroundingRectangle(t, color=ORANGE, buff=0.5)
        self.play(FadeOut(r1), Create(r2), run_time=1.0)
        c2 = cap("SurroundingRectangle(t, buff=0.5)",
                 "buff 只外扩框，文字坐标和字号都不动", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.7)
        self.play(FadeOut(c2), run_time=0.3)

        g = VGroup(Circle(radius=0.5, color=BLUE, stroke_width=5),
                   cn("标注", 40)).arrange(RIGHT, buff=0.7)
        g.move_to(UP * 0.6)
        r3 = SurroundingRectangle(g, color=GREEN, buff=0.25)
        self.play(FadeOut(r2), FadeOut(t), run_time=0.6)
        self.play(FadeIn(g), run_time=0.8)
        self.play(Create(r3), run_time=0.9)
        c3 = cap("SurroundingRectangle(*mobjects)",
                 "签名是 *mobjects，一组对象能框进同一个框", GREEN)
        self.play(FadeIn(c3), run_time=0.5)
        self.wait(1.9)
