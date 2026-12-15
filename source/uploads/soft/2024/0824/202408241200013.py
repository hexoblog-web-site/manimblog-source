# -*- coding: utf-8 -*-
"""最坑的一步：Annulus 默认 stroke_width=0，光关填充就什么都看不见。"""
from manim import *

INK = "#1E293B"
SUB = "#475569"
BG = "#F5F8FD"
BLUE = "#2563EB"
ROSE = "#E11D48"
ORANGE = "#F97316"
TEAL = "#0E9F9F"


def cn(txt, size=18, color=INK):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=BLUE):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=BLUE):
    return VGroup(mono(code, 18, color), cn(text, 17, SUB)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.28)


class AnnulusOutline(Scene):
    def construct(self):
        self.camera.background_color = BG
        title = cn("最容易翻车的一步：环突然不见了", 28).to_edge(
            UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)

        ring = Annulus(inner_radius=0.9, outer_radius=1.9, color=BLUE,
                       fill_opacity=1, stroke_width=0)
        self.play(FadeIn(ring), run_time=0.9)
        c0 = cap("fill_opacity=1, stroke_width=0",
                 "默认参数下只有填充，没有描边，所以它看起来是一整块")
        self.play(FadeIn(c0), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c0), run_time=0.3)

        c1 = cap("ring.set_fill(opacity=0)",
                 "填充归零，描边宽度还是 0：两个 0 相加，画面上什么都不剩")
        self.play(ring.animate.set_fill(opacity=0), run_time=1.2)
        self.play(FadeIn(c1), run_time=0.5)
        self.wait(1.6)
        self.play(FadeOut(c1), run_time=0.3)

        q = cn("？", 44, ROSE).move_to(ORIGIN)
        ghost = DashedVMobject(Circle(radius=1.4), num_dashes=48)
        ghost.set_stroke(width=1.5, color="#94A3B8", opacity=0.85)
        c2 = cap("get_stroke_width() -> 0",
                 "不是对象消失了，是它本来就没有边可画", ROSE)
        self.play(FadeIn(q), FadeIn(ghost), FadeIn(c2), run_time=0.8)
        self.wait(1.6)
        self.play(FadeOut(q), FadeOut(ghost), FadeOut(c2), run_time=0.3)

        c3 = cap("ring.set_stroke(width=6, color=ORANGE)",
                 "先给描边宽度，再关填充，才得到一条线稿圆环", ORANGE)
        self.play(ring.animate.set_stroke(width=6, color=ORANGE),
                  run_time=1.4)
        self.play(FadeIn(c3), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(c3), run_time=0.3)

        c4 = cap("fill -> area, stroke -> line",
                 "两个开关分开管，关掉一个另一个不会跟着变", TEAL)
        self.play(FadeIn(c4), run_time=0.5)
        self.wait(1.8)
