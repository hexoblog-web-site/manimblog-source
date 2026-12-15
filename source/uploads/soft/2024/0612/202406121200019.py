# -*- coding: utf-8 -*-
"""066 支4: 原稿没讲清的三点 —— length 别名 radius、other_angle 负值、Elbow width 歧义。"""
from manim import *


class AnglePitfalls(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("三个原稿没讲清的细节", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.8, RIGHT * 6.8, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        rows = [
            ("1", "RightAngle(length=0.4)", "实际是 radius 的别名：radius 属性=0.4，没有 length 属性", BLUE),
            ("2", "other_angle=True", "get_value(degrees=True) 返回 -71.57（带负号的小角）", GREEN),
            ("3", "Elbow(width=0.5)", "width 属性实测=0.707，是对角长度不是边长", ORANGE),
        ]
        cards = VGroup()
        for num, code, desc, color in rows:
            c = Text(code, font_size=19, color=color, font="Consolas")
            d = Text(desc, font_size=17, color=GREY_B, **kw)
            badge = Text(num, font_size=18, color=WHITE, font="Consolas").scale(0.9)
            badge_box = Square(side_length=0.45, fill_color=color, fill_opacity=1, stroke_width=0)
            row = VGroup(VGroup(badge_box, badge), VGroup(c, d).arrange(DOWN, buff=0.15, aligned_edge=LEFT)).arrange(RIGHT, buff=0.4)
            cards.add(row)
        cards.arrange(DOWN, buff=0.7, aligned_edge=LEFT).shift(DOWN * 0.3)
        for row in cards:
            self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.7)

        note = Text("这三个坑都来自「参数名 ≠ 内部属性」；用 getattr 实测才靠谱",
                    font_size=18, color=TEAL, **kw).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)
