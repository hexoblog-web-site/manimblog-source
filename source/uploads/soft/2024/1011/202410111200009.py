# -*- coding: utf-8 -*-
"""用 x/y/z_axis_config 改颜色与粗细；get_axis_labels 返回 VGroup 要自己上屏。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class AxisColorLabels(ThreeDScene):
    def hud(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-50 * DEGREES)
        title = self.hud(cn("自定义三轴的颜色、粗细与标签", 26).to_edge(
            UP, buff=0.26))
        axes = ThreeDAxes(
            x_axis_config=dict(color=RED, stroke_width=2),
            y_axis_config=dict(color=GREEN, stroke_width=4),
            z_axis_config=dict(color=BLUE, stroke_width=6),
        ).scale(0.62)
        labels = axes.get_axis_labels(
            Text("人口", font="STLiti", font_size=24, color=RED),
            Text("年龄", font="STLiti", font_size=24, color=GREEN),
            Text("收入", font="STLiti", font_size=24, color=BLUE),
        )
        legend = VGroup(
            Text("x 轴  人口", font="STLiti", font_size=20, color=RED),
            Text("y 轴  年龄", font="STLiti", font_size=20, color=GREEN),
            Text("z 轴  收入", font="STLiti", font_size=20, color=BLUE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).to_corner(DL)
        self.hud(legend)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(axes), run_time=1.3)
        self.play(LaggedStart(*[FadeIn(x) for x in labels],
                              lag_ratio=0.25, run_time=1.1))
        self.play(FadeIn(legend), run_time=0.6)
        c0 = cap("get_axis_labels -> VGroup",
                 "返回 VGroup，必须自己 add / play 才会上屏")
        self.hud(c0)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(c0), run_time=0.3)
        c1 = cap("add_fixed_in_frame_mobjects(legend)",
                 "屏幕说明钉在画面帧上，不会被相机转歪", TEAL_C)
        self.hud(c1)
        self.play(FadeIn(c1), run_time=0.5)
        self.move_camera(phi=58 * DEGREES, theta=-70 * DEGREES, run_time=1.0)
        self.wait(1.2)
