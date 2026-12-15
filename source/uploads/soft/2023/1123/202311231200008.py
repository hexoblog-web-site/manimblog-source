# -*- coding: utf-8 -*-
"""019-S1：stroke_color 只改描边，fill 不动。0.22.1 实测。"""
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


class StrokeColorOnly(Scene):
    """stroke_color 只写描边层；fill_color / fill_opacity 保持原样。"""

    def construct(self):
        title = VGroup(
            cn("只改描边：", 28, BLUE_B),
            mono("stroke_color", 24, BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 三只圆填充完全相同（YELLOW / 0.5），只有描边色不同
        common = dict(radius=0.92, fill_color=YELLOW, fill_opacity=0.5, stroke_width=6)
        c1 = Circle(**common, stroke_color=RED).move_to(LEFT * 4.3 + UP * 0.7)
        c2 = Circle(**common, stroke_color=BLUE).move_to(UP * 0.7)
        c3 = Circle(**common, stroke_color=GREEN).move_to(RIGHT * 4.3 + UP * 0.7)
        self.play(*[FadeIn(c) for c in (c1, c2, c3)], run_time=1.0)

        labels = VGroup(
            cap("黄底 + 红边", "stroke=RED", RED_B, 14).next_to(c1, DOWN, buff=0.3),
            cap("黄底 + 蓝边", "stroke=BLUE", BLUE_B, 14).next_to(c2, DOWN, buff=0.3),
            cap("黄底 + 绿边", "stroke=GREEN", GREEN_B, 14).next_to(c3, DOWN, buff=0.3),
        )
        self.play(FadeIn(labels), run_time=0.5)

        proof = VGroup(
            VGroup(
                mono("fill=#F7D96F", 15, GOLD),
                cn("（三只都一样）/ ", 15, GOLD),
                mono("stroke", 15, GOLD),
                cn(" 各不同", 15, GOLD),
            ).arrange(RIGHT, buff=0.05),
            VGroup(
                cn("实测：", 15, GOLD),
                mono("stroke_color", 15, GOLD),
                cn(" 只碰描边，填充层原封不动", 15, GOLD),
            ).arrange(RIGHT, buff=0.05),
        ).arrange(DOWN, buff=0.12).move_to(DOWN * 1.65)
        self.play(FadeIn(proof), run_time=0.6)

        hint = VGroup(
            cn("对比 ", 14, YELLOW),
            mono("color", 14, YELLOW),
            cn("：", 14, YELLOW),
            mono("color", 14, YELLOW),
            cn(" 改两层，", 14, YELLOW),
            mono("stroke_color", 14, YELLOW),
            cn(" 只改一层", 14, YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.75)
        self.play(FadeIn(hint), run_time=0.5)
        self.wait(1.6)
