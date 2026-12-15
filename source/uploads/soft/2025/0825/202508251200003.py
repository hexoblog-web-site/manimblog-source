# -*- coding: utf-8 -*-
"""一条亮核心叠五层渐淡宽描边，逐层显出光晕。"""
from manim import *
import numpy as np

CN = "STLiti"
MONO = "Consolas"
CYAN = "#4aa8ff"
MINT = "#5ee0b0"
AMBER = "#ffc857"
DIM = "#8a93b0"
BG = "#0d1018"

WIDTHS = [8, 16, 26, 40, 56]
ALPHAS = [0.75, 0.38, 0.18, 0.08, 0.03]


def head(cn, en):
    t = Text(cn, font=CN, font_size=26).to_edge(UP, buff=0.35)
    s = Text(en, font=MONO, font_size=16, color=CYAN)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=19, color=AMBER).to_edge(DOWN)


class GlowLayers(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("发光 = 亮核心 + 渐淡的宽描边",
                      "bright core + 5 translucent wide strokes"))

        core = Line(LEFT * 3.6, RIGHT * 3.6, color="#cfe9ff")
        core.set_stroke(width=4.0, opacity=1.0)
        layers = VGroup(*[
            core.copy().set_stroke(color="#3d9bff", width=w, opacity=a)
            for w, a in zip(WIDTHS, ALPHAS)
        ])
        self.add(layers, core)

        lab = Text("五层描边：宽度依次 8 16 26 40 56", font=CN,
                   font_size=17, color=DIM).move_to([0, -1.35, 0])
        self.add(lab)

        # 逐层淡入，让观众看到光晕是怎么叠出来的
        self.play(Create(core), run_time=0.8)
        for lay in reversed(layers):
            self.play(FadeIn(lay), run_time=0.22)
        self.wait(0.6)

        pulse = Text("核心保持亮，外层渐变淡", font=CN, font_size=18,
                     color=MINT).move_to([0, -1.25, 0])
        self.play(Transform(lab, pulse), run_time=0.3)
        self.play(FadeIn(foot("越往外越宽、越淡，边缘就柔和")), run_time=0.4)
        self.wait(1.4)
