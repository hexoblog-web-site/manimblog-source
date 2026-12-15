# -*- coding: utf-8 -*-
# 一个 play 里塞多支动画是并行；AnimationGroup 的 lag_ratio 才能做错峰
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> ParallelDemo

from manim import *


class ParallelDemo(Scene):
    def construct(self):
        title = Text("一次 play，多支动画", font_size=34)
        title.to_edge(UP, buff=0.35)
        title.add_background_rectangle(opacity=0.85, buff=0.12)
        self.play(Write(title))
        self.bring_to_front(title)

        shapes = VGroup(
            Circle(radius=0.5, color=BLUE, stroke_width=5),
            Square(side_length=0.9, color=GREEN, stroke_width=5),
            Triangle(color=ORANGE, stroke_width=5).scale(0.62),
        ).arrange(RIGHT, buff=2.0).move_to(UP * 1.75)

        l1 = Text("self.play(a, b, c)：同时开始", font_size=23)
        l1.move_to(UP * 0.75)
        self.play(*[FadeIn(s) for s in shapes], Write(l1), run_time=1.2)
        self.play(*[Rotate(s, PI / 4) for s in shapes], run_time=1.4)
        self.wait(0.4)

        bars = VGroup(*[
            Rectangle(width=2.3, height=0.34, color=color, fill_opacity=0.8,
                      stroke_width=0)
            for color in (BLUE, GREEN, ORANGE)
        ]).arrange(RIGHT, buff=0.45).move_to(DOWN * 2.1)

        l2 = Text("AnimationGroup(lag_ratio=0.5)：错峰", font_size=23)
        l2.move_to(DOWN * 0.35)
        self.play(Write(l2), run_time=0.8)
        self.play(AnimationGroup(*[GrowFromEdge(b, LEFT) for b in bars],
                                 lag_ratio=0.5), run_time=2.0)
        self.wait(0.6)

        note = Text("并行靠并列参数，错峰靠 lag_ratio", font_size=23)
        note.to_edge(DOWN, buff=0.4)
        self.play(Write(note), run_time=0.9)
        self.wait(1.4)
