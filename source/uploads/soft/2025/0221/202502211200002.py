# -*- coding: utf-8 -*-
"""activate_zooming 的 animate 开关：会额外播两段动画并把框/窗加进前景。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class ActivateZoom(ZoomedScene):
    def construct(self):
        title = cn("激活缩放：一次调用做了三件事", 26).to_edge(
            UP, buff=0.26).shift(LEFT * 1.4)
        self.play(FadeIn(title), run_time=0.6)

        text = cn("Z", 44, BLUE_C).move_to(LEFT * 2.6 + DOWN * 0.3)
        dots = VGroup(*[Dot(p, color=c, radius=0.08)
                        for p, c in [(RIGHT * 0.6 + UP * 0.6, RED),
                                     (RIGHT * 1.8 + DOWN * 0.4, GREEN),
                                     (RIGHT * 3.0 + UP * 0.5, YELLOW)]])
        self.play(FadeIn(text), FadeIn(dots), run_time=0.9)

        c0 = cap("activate_zooming(animate=False)",
                 "标记激活、把框和窗加进前景，不播动画", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.activate_zooming(animate=False)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("get_zoom_in_animation()",
                 "取景框从整屏收回小框，返回 ApplyMethod", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(self.get_zoom_in_animation(run_time=1.6))
        self.wait(1.2)
        self.play(FadeOut(c1), run_time=0.3)

        c2 = cap("get_zoomed_display_pop_out_animation()",
                 "显示窗从贴合框的位置弹回角落", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.play(self.get_zoomed_display_pop_out_animation(), run_time=1.2)
        self.wait(1.4)
