# -*- coding: utf-8 -*-
"""官方 ManimCELogo 复现：四个图形按 VGroup 顺序逐层淡入。"""
from manim import *


def cn(txt, size=18, color="#343434"):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color="#525893"):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color="#525893"):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class LogoOfficial(Scene):
    def construct(self):
        self.camera.background_color = "#ece6e2"
        title = cn("官方 Logo：三图形加一个字母", 30).to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)

        m = MathTex(r"\mathbb{M}", fill_color="#343434").scale(7)
        m.shift(2.25 * LEFT + 1.5 * UP)
        circle = Circle(color="#87c2a5", fill_opacity=1).shift(LEFT)
        square = Square(color="#525893", fill_opacity=1).shift(UP)
        tri = Triangle(color="#e07a5f", fill_opacity=1).shift(RIGHT)
        logo = VGroup(tri, square, circle, m)
        logo.move_to(ORIGIN).shift(DOWN * 0.12)

        c0 = cap("VGroup(tri, square, circle, m)", "参数从前到后，就是绘制从下到上")
        self.play(FadeIn(tri), run_time=0.6)
        self.play(FadeIn(square), run_time=0.6)
        self.play(FadeIn(circle), run_time=0.6)
        self.play(FadeIn(m), run_time=0.8)
        self.wait(0.6)
        self.play(FadeIn(c0), run_time=0.4)
        self.wait(2.0)

        c1 = cap("m listed last -> m stays on top", "把 m 挪到最前，黑色字母就会被盖住")
        self.play(FadeOut(c0), FadeIn(c1), run_time=0.4)
        self.wait(2.6)
