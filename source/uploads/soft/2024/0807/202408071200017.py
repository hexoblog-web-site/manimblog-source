# -*- coding: utf-8 -*-
"""默认值陷阱：结果不继承颜色、默认不填充；同形状相减静默返回空对象。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def head(en, zh, size=36, color=BLUE_B):
    return VGroup(mono(en, size, color), cn(zh, size - 3)).arrange(
        RIGHT, buff=0.3).to_edge(UP, buff=0.34)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.22)


class DefaultPitfalls(Scene):
    def construct(self):
        title = head("fill_opacity", "两个默认值陷阱")
        sub = cn("结果既不继承入参颜色，也不会自动填充", 21, GREY_A)
        sub.next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), run_time=0.7)
        self.play(FadeIn(sub, shift=DOWN * 0.1), run_time=0.5)

        def pair(cx):
            s = Square(side_length=2.3, color=BLUE, fill_opacity=0.22,
                       stroke_width=4).move_to([cx - 0.35, 0.35, 0])
            c = Circle(radius=0.85, color=YELLOW, fill_opacity=0.22,
                       stroke_width=4).move_to([cx + 0.75, 0.35, 0])
            return s, c

        s1, c1 = pair(-3.3)
        d1 = Difference(s1, c1).move_to([-3.3, 0.35, 0])
        lab1 = VGroup(mono("Difference(s, c)", 17, WHITE),
                      cn("默认：白描边、填充为 0", 17, GREY_A)
                      ).arrange(DOWN, buff=0.12).move_to([-3.3, -1.5, 0])
        self.play(Create(d1), run_time=0.8)
        self.play(FadeIn(lab1), run_time=0.6)

        s2, c2 = pair(3.3)
        d2 = Difference(s2, c2, color=GREEN, fill_opacity=0.8,
                        stroke_width=4).move_to([3.3, 0.35, 0])
        lab2 = VGroup(mono("color=GREEN, fill_opacity=0.8", 17, GREEN),
                      cn("显式传参：才看得见面", 17, GREY_A)
                      ).arrange(DOWN, buff=0.12).move_to([3.3, -1.5, 0])
        self.play(Create(d2), run_time=0.8)
        self.play(FadeIn(lab2), run_time=0.6)

        c0 = cap("fill_opacity = 0.0", "不传颜色也不传填充，拿到的是空心的壳")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(2.0)
        self.play(FadeOut(c0), FadeOut(d1), FadeOut(lab1),
                  FadeOut(d2), FadeOut(lab2), run_time=0.6)

        sq = Square(side_length=2.2, color=BLUE, stroke_width=4,
                    fill_opacity=0.2).move_to([-3.2, 0.0, 0])
        sq2 = Square(side_length=2.2, color=YELLOW, stroke_width=4,
                     fill_opacity=0.2).move_to([-3.2, 0.0, 0])
        empty = Difference(sq, sq2, color=RED, stroke_width=4)
        same = cn("两个一模一样的正方形相减", 20, GREY_A).move_to([-3.2, 1.8, 0])
        que = mono("?", 64, RED).move_to([-0.3, 0.0, 0])
        info = VGroup(
            mono("points = %d" % empty.get_num_points(), 22, RED),
            cn("静默返回空对象，不报错", 19, GREY_A),
        ).arrange(DOWN, buff=0.16).move_to([2.9, 0.0, 0])
        self.play(Create(sq), run_time=0.7)
        self.play(Create(sq2), run_time=0.7)
        self.play(FadeIn(same), run_time=0.5)
        self.play(TransformFromCopy(sq, que), run_time=0.9)
        self.play(FadeIn(info), run_time=0.7)

        c1t = cap("Difference(sq, sq)", "完全重合时结果为空，画面直接消失")
        self.play(FadeIn(c1t), run_time=0.5)
        self.wait(2.4)
