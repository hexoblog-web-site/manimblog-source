# -*- coding: utf-8 -*-
"""019-S4：综合描边配色应用——fill/stroke 分工、set_stroke 保留原值、set_style 一次设多项。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


def cn(txt, size=17, color=WHITE):
    return Text(txt, font=CN, font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font=MONO, font_size=size, color=color)


def cap(cn_txt, en_txt, color=YELLOW, size=15):
    return VGroup(mono(en_txt, size, color), cn(cn_txt, size, color)).arrange(
        RIGHT, buff=0.12)


class StrokePaletteApply(Scene):
    """三件套：fill_color 定底色 / stroke_color 定边色 / stroke_width 定粗细；set_style 一次配齐。"""

    def construct(self):
        title = VGroup(
            cn("综合配色：", 28, BLUE_B),
            mono("set_stroke / set_style", 22, BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 三种图形：填充层各不相同，描边层各自独立配置
        c = Circle(radius=0.85).set_fill(TEAL, 0.6).set_stroke(GOLD, 9).move_to(LEFT * 4.3 + UP * 0.7)
        s = Square(side_length=1.7).set_fill(RED, 0.4).set_stroke(BLUE, 12).move_to(UP * 0.7)
        t = Polygon([-0.9, -0.78, 0], [0.9, -0.78, 0], [0, 0.95, 0]) \
            .set_fill(PURPLE, 0.55).set_stroke(GREEN_B, 7).move_to(RIGHT * 4.3 + UP * 0.7)
        self.play(*[Create(o) for o in (c, s, t)], run_time=1.4)

        labels = VGroup(
            cap("青底金边 9", "Circle", GOLD, 14).next_to(c, DOWN, buff=0.3),
            cap("红底蓝边 12", "Square", BLUE_B, 14).next_to(s, DOWN, buff=0.3),
            cap("紫底绿边 7", "Polygon", GREEN_B, 14).next_to(t, DOWN, buff=0.3),
        )
        self.play(FadeIn(labels), run_time=0.5)

        # 实测：set_stroke 不传 width 时保留原值
        keep = Circle(radius=0.42, stroke_color=WHITE, stroke_width=10)\
            .set_stroke(MAROON).move_to(LEFT * 4.3 + DOWN * 1.35)
        self.play(FadeIn(keep), run_time=0.4)
        keep_lab = VGroup(
            mono("set_stroke(MAROON)", 13, MAROON),
            cn("宽度仍是 10", 13, MAROON),
        ).arrange(DOWN, buff=0.06).next_to(keep, RIGHT, buff=0.25)
        self.play(FadeIn(keep_lab), run_time=0.4)

        # set_style 一次设多项
        styled = Circle(radius=0.42).set_style(
            fill_color=YELLOW, fill_opacity=0.7,
            stroke_color=GOLD, stroke_width=10, stroke_opacity=0.8
        ).move_to(RIGHT * 4.3 + DOWN * 1.35)
        self.play(FadeIn(styled), run_time=0.4)
        styled_lab = VGroup(
            mono("set_style(...)", 13, GOLD),
            cn("一次配齐五层属性", 13, GOLD),
        ).arrange(DOWN, buff=0.06).next_to(styled, LEFT, buff=0.25)
        self.play(FadeIn(styled_lab), run_time=0.4)

        note = VGroup(
            cn("分层配色：", 14, YELLOW),
            mono("fill_color", 14, YELLOW),
            cn(" 管底色，", 14, YELLOW),
            mono("stroke_color", 14, YELLOW),
            cn(" 管边色，", 14, YELLOW),
            mono("stroke_width", 14, YELLOW),
            cn(" 管粗细", 14, YELLOW),
        ).arrange(RIGHT, buff=0.05).move_to(DOWN * 2.65)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.6)
