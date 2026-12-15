# -*- coding: utf-8 -*-
"""VGroup 内的绘制顺序，以及 z_index 如何覆盖顺序。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class LayerOrder(Scene):
    def construct(self):
        title = VGroup(cn("顺序决定层级，", 30), mono("z_index", 30),
                       cn(" 覆盖顺序", 30)).arrange(RIGHT, buff=0.1)
        title.to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.4)

        red = Square(side_length=2.6, color="#e07a5f", fill_opacity=1,
                     stroke_opacity=0).move_to([-0.8, -0.3, 0])
        blue = Square(side_length=2.6, color="#525893", fill_opacity=1,
                      stroke_opacity=0).move_to([0.8, -0.3, 0])
        la = mono("A", 46, "#ffffff").move_to([-1.6, -0.3, 0])
        lb = mono("B", 46, "#ffffff").move_to([1.6, -0.3, 0])
        la.set_z_index(10)
        lb.set_z_index(10)
        zone = DashedVMobject(Rectangle(width=1.0, height=2.6, color=YELLOW,
                                        stroke_width=2).move_to([0, -0.3, 0]),
                              num_dashes=20)
        zone.set_z_index(5)
        self.play(FadeIn(red), FadeIn(blue), run_time=0.7)
        self.play(FadeIn(la), FadeIn(lb), run_time=0.4)
        c0 = cap("VGroup(red, blue)", "blue 后加入，重叠区显示的是蓝色")
        self.play(FadeIn(c0), FadeIn(zone), run_time=0.4)
        self.wait(1.8)

        red.set_z_index(1)
        self.play(Indicate(red, color=YELLOW, scale_factor=1.05), run_time=0.9)
        c1 = cap("red.set_z_index(1)", "z_index 更大就后画，红色压住蓝色", TEAL)
        self.play(FadeOut(c0), FadeIn(c1), run_time=0.4)
        self.wait(2.0)

        blue.set_z_index(2)
        self.play(Indicate(blue, color=YELLOW, scale_factor=1.05), run_time=0.9)
        c2 = cap("blue.set_z_index(2)", "谁大谁在上，与 VGroup 里的先后无关", TEAL)
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.4)
        self.wait(2.4)
