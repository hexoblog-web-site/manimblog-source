# -*- coding: utf-8 -*-
"""取景框追点：frame.move_to 跟随运动中的点，缩放窗里看细节。"""
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class FrameFollow(ZoomedScene):
    def __init__(self, **kwargs):
        super().__init__(zoomed_display_height=2.2,
                         zoomed_display_width=3.6,
                         zoomed_display_center=RIGHT * 3.3 + UP * 2.0,
                         zoom_factor=0.35, **kwargs)

    def construct(self):
        title = cn("取景框跟着点走", 26).to_edge(
            UP, buff=0.26).shift(LEFT * 2.2)
        self.play(FadeIn(title), run_time=0.6)

        arc = Arc(radius=1.6, start_angle=PI, angle=PI,
                  arc_center=LEFT * 2.0 + DOWN * 0.4)
        path = DashedVMobject(arc, num_dashes=40, color=GREY_B)
        dot = Dot(LEFT * 3.6 + DOWN * 0.4, color=YELLOW, radius=0.12)
        self.play(Create(path), FadeIn(dot), run_time=1.0)
        self.activate_zooming(animate=False)

        def updater(mob, dt):
            mob.move_to(dot.get_center())

        self.zoomed_camera.frame.add_updater(updater)
        self.play(MoveAlongPath(dot, arc), run_time=3.6)
        self.zoomed_camera.frame.clear_updaters()

        c0 = cap("frame.add_updater(move_to(dot))",
                 "每帧追点，缩放窗里始终是局部", ORANGE)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.5)
