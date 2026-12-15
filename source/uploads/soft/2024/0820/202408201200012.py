# -*- coding: utf-8 -*-
"""RegularPolygon：一个 n 搞定，默认半径 1，奇数边从正上方起。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class RegularBuild(Scene):
    def construct(self):
        title = cn("正多边形：给边数就够了", 26).to_edge(UP, buff=0.24)
        self.play(FadeIn(title), run_time=0.5)

        c0 = cap("RegularPolygon(n=6)", "一个整数给边数，顶点自动落在半径 1 的圆上")
        self.play(FadeIn(c0), run_time=0.4)
        row = VGroup()
        for n, col, dx in ((3, GREEN, -4.1), (5, TEAL, 0.0), (6, BLUE, 4.1)):
            p = RegularPolygon(n, color=col, fill_opacity=0.2)
            p.scale(1.15)
            tag = mono("n = %d" % n, 20, col).next_to(p, DOWN, buff=0.42)
            p.shift(UP * 0.55 + RIGHT * dx)
            tag.shift(RIGHT * dx)
            row.add(p, tag)
            self.play(Create(p), FadeIn(tag), run_time=0.85)
        self.wait(1.3)

        c1 = cap("start_angle=None", "偶数边从 0 度起，奇数边自动抬到 90 度")
        self.play(ReplacementTransform(c0, c1), run_time=0.4)
        self.play(FadeOut(row), run_time=0.6)

        left = RegularPolygon(5, color=TEAL, fill_opacity=0.2).scale(1.5)
        left.shift(LEFT * 3.2 + UP * 0.4)
        right = RegularPolygon(5, start_angle=0, color=ORANGE,
                               fill_opacity=0.2).scale(1.5)
        right.shift(RIGHT * 3.2 + UP * 0.4)
        d1 = Dot(left.get_vertices()[0], color=TEAL, radius=0.09)
        d2 = Dot(right.get_vertices()[0], color=ORANGE, radius=0.09)
        t1 = cn("默认：尖角朝上", 19, TEAL).next_to(left, DOWN, buff=0.4)
        t2 = cn("start_angle=0", 19, ORANGE).next_to(right, DOWN, buff=0.4)
        self.play(Create(left), Create(right), run_time=1.2)
        self.play(FadeIn(d1, d2, t1, t2), run_time=0.6)
        self.wait(1.6)

        warn = mono("RegularPolygon(5, density=2)", 22, RED)
        warn2 = cn("density 硬编码为 1，传了就 TypeError", 20, RED)
        box = VGroup(warn, warn2).arrange(DOWN, buff=0.16).move_to(UP * 2.45)
        c2 = cap("RegularPolygon(5, density=2)", "density 写死成 1，传它就报 TypeError",
                 RED_C)
        self.play(ReplacementTransform(c1, c2), run_time=0.4)
        self.play(FadeIn(box), run_time=0.6)
        self.wait(1.8)
