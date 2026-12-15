# -*- coding: utf-8 -*-
# FadeOut 只是从场景里摘掉，对象本身还在，同一个对象可以反复进出
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> FadeOutDemo

from manim import *


class FadeOutDemo(Scene):
    def construct(self):
        title = Text("FadeOut：退场不等于消失", font_size=34)
        title.to_edge(UP, buff=0.35)
        title.add_background_rectangle(opacity=0.85, buff=0.12)
        self.play(Write(title))
        self.bring_to_front(title)

        a = Square(side_length=1.5, color=BLUE, stroke_width=6)
        a.move_to(LEFT * 2.8 + UP * 0.4)
        b = Square(side_length=1.5, color=GREEN, stroke_width=6)
        b.move_to(RIGHT * 2.8 + UP * 0.4)

        la = Text("A：进出两次", font_size=24, color=BLUE)
        la.next_to(a, DOWN, buff=0.6)
        lb = Text("B：只进不出", font_size=24, color=GREEN)
        lb.next_to(b, DOWN, buff=0.6)

        self.play(FadeIn(a), FadeIn(b), Write(la), Write(lb), run_time=1.2)
        self.wait(0.6)

        tag1 = Text("A 退场", font_size=24, color=GREY_B)
        tag1.move_to([-2.8, -1.9, 0])
        self.play(FadeOut(a), Write(tag1), run_time=1.2)
        self.wait(0.5)

        # 同一个 a，换个入口再进一次
        tag2 = Text("还是那个 a，又回来了", font_size=24, color=GREY_B)
        tag2.move_to([-2.8, -1.9, 0])
        self.play(FadeIn(a, shift=UP * 0.5), ReplacementTransform(tag1, tag2),
                  run_time=1.2)
        self.wait(1.0)

        note = Text("没被 FadeOut 的 b 一直留在场景里", font_size=24)
        note.to_edge(DOWN, buff=0.4)
        self.play(Write(note), run_time=0.9)
        self.wait(1.6)
