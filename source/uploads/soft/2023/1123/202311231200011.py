# -*- coding: utf-8 -*-
"""019-S2：fill_color 与 fill_opacity——填充层独立控制。0.22.1 实测。"""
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


class FillColorOpacity(Scene):
    """fill_color 定颜色、fill_opacity 定透明度；stroke_opacity 独立不受影响。"""

    def construct(self):
        title = VGroup(
            cn("填充层：", 28, BLUE_B),
            mono("fill_color / fill_opacity", 22, BLUE_B),
        ).arrange(RIGHT, buff=0.16).to_edge(UP, buff=0.42)
        self.play(FadeIn(title), run_time=0.5)

        # 灰底条：透明度要压在背景上才看得出来
        bar = Rectangle(width=12.2, height=1.5, fill_color=GREY_D,
                        fill_opacity=1, stroke_width=0).move_to(UP * 0.8)
        vals = [0.0, 0.25, 0.5, 0.75, 1.0]
        dots = VGroup(*[
            Circle(radius=0.62, fill_color=TEAL, fill_opacity=op,
                   stroke_color=WHITE, stroke_width=3)
            .move_to(LEFT * 5 + RIGHT * 2.5 * i + UP * 0.8)
            for i, op in enumerate(vals)
        ])
        self.play(FadeIn(bar), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.12), run_time=1.4)

        labs = VGroup(*[
            mono("%.2f" % v, 16, GREY_B).next_to(d, DOWN, buff=0.22)
            for v, d in zip(vals, dots)
        ])
        self.play(FadeIn(labs), run_time=0.4)

        proof = VGroup(
            VGroup(
                mono("stroke_opacity=1", 15, GOLD),
                cn(" 始终不变 / ", 15, GOLD),
                mono("fill_opacity", 15, GOLD),
                cn(" 独立", 15, GOLD),
            ).arrange(RIGHT, buff=0.05),
            VGroup(
                mono("fill_opacity=0", 15, GOLD),
                cn(" 不等于删除：对象仍占位、仍参与排版", 15, GOLD),
            ).arrange(RIGHT, buff=0.05),
        ).arrange(DOWN, buff=0.12).move_to(DOWN * 1.35)
        self.play(FadeIn(proof), run_time=0.6)

        hint = VGroup(
            mono("set_fill(TEAL, 0.5)", 15, YELLOW),
            cn("：颜色与透明度一次给；", 15, YELLOW),
            mono("set_fill(opacity=0.5)", 15, YELLOW),
            cn("：只改透明度", 15, YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 2.5)
        self.play(FadeIn(hint), run_time=0.5)
        self.wait(1.6)
