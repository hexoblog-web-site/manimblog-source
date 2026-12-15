# -*- coding: utf-8 -*-
"""154-1 实证：CyclicReplace 的轮转方向，三次循环回到原位。"""
from manim import *


class CycleDirection(Scene):
    def construct(self):
        title = Text("CyclicReplace：谁去谁的位置？",
                     font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        colors = [BLUE, YELLOW, GREEN_B]
        shapes = VGroup(*[
            VGroup(Circle().set_fill(c, 0.30).set_stroke(c, 4),
                   Text(n, font_size=25, color=WHITE))
            for c, n in zip(colors, ("A", "B", "C"))
        ])
        shapes.arrange(RIGHT, buff=2.6).move_to([0, 1.05, 0])

        slots = VGroup(*[
            Text("位置 %d" % (i + 1), font_size=19, color=GREY_B)
            for i in range(3)
        ])
        for i, s in enumerate(slots):
            s.move_to([shapes[i].get_center()[0], -0.05, 0])

        rule = Text("最后一个绕回第一个：C→A 位，A→B 位，B→C 位",
                    font_size=21, color=GREY_A)
        rule.move_to([0, -1.05, 0])
        note = Text("跑满 3 次，三个对象回到起点",
                    font_size=19, color=GREY_B)
        note.move_to([0, -1.55, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(shapes), run_time=0.8)
        self.play(FadeIn(slots), FadeIn(rule), run_time=0.6)
        self.wait(0.4)

        for i in range(3):
            tag = Text("第 %d 次" % (i + 1), font_size=23, color=ORANGE)
            tag.to_edge(LEFT, buff=0.6).shift(DOWN * 0.4)
            self.play(FadeIn(tag), run_time=0.3)
            self.play(CyclicReplace(*shapes, path_arc=0), run_time=1.35)
            self.play(FadeOut(tag), run_time=0.25)

        badge = RoundedRectangle(corner_radius=0.14, width=7.6, height=0.85,
                                 stroke_color=GREEN_B, stroke_width=2.5,
                                 fill_color=GREEN_B, fill_opacity=0.12)
        ok = Text("3 次轮转 = 恒等变换", font_size=24, color=GREEN_B)
        VGroup(badge, ok).move_to([0, -2.35, 0])
        self.play(FadeIn(note), run_time=0.4)
        self.play(FadeIn(VGroup(badge, ok)), run_time=0.6)
        self.wait(1.0)
