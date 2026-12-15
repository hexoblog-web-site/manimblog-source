# -*- coding: utf-8 -*-
"""updater 与 play 配合：动画期间的帧也在更新。"""
import numpy as np
from manim import *


def cn(txt, size=17, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=17, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class UpdaterWithPlay(Scene):
    def construct(self):
        title = cn("动画期间，updater 照常跑", 26).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        orb = Dot(LEFT * 2.6, color=YELLOW, radius=0.14)
        ring = Circle(radius=0.3, color=YELLOW, stroke_width=2).move_to(
            orb.get_center())
        self.play(FadeIn(orb), Create(ring), run_time=0.7)

        def follow(mob, dt):
            mob.move_to(orb.get_center())

        ring.add_updater(follow)
        c0 = cap("ring.add_updater(follow)",
                 "圈每帧对齐小球，不用手动重画", YELLOW)
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.0)
        self.play(FadeOut(c0), run_time=0.3)

        self.play(orb.animate.move_to(RIGHT * 2.6 + UP * 1.2),
                  run_time=2.0)
        self.play(orb.animate.move_to(RIGHT * 1.4 + DOWN * 1.6),
                  run_time=1.6)
        c1 = cap("move_to + follow",
                 "动画与 updater 叠加，圈始终跟着球", TEAL_C)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c1), run_time=0.3)

        ring.remove_updater(follow)
        self.play(orb.animate.shift(UP * 1.0), run_time=1.0)
        c2 = cap("remove_updater(follow)",
                 "摘掉后圈停在原地，不再跟随", ORANGE)
        self.play(FadeIn(c2), run_time=0.5)
        self.wait(1.4)
