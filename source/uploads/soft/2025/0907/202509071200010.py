# -*- coding: utf-8 -*-
"""run_time 之后接 wait，和直接把 run_time 拉长，有什么区别。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"
AMBER = "#ffb02e"
MINT = "#5ee0b0"
GREY = "#3a4260"
DIM = "#8a93b0"
BG = "#0d1018"


def head(cn, en):
    t = Text(cn, font=CN, font_size=27).to_edge(UP)
    s = Text(en, font=MONO, font_size=19, color=AMBER)
    s.next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font=CN, font_size=20, color=AMBER).to_edge(DOWN)


def tag(cn, en, color):
    a = Text(cn, font=CN, font_size=15, color=color)
    b = Text(en, font=MONO, font_size=15, color=color)
    return VGroup(a, b).arrange(RIGHT, buff=0.10, aligned_edge=DOWN)


class WaitVsStretch(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(head("多出来的两秒，花在哪了",
                      "run_time=2 + wait(2)   vs   run_time=4"))

        x0, x1 = -3.90, 4.10
        travel = 7.55

        def strip(y, color, opacity):
            seg = Rectangle(width=4.0, height=0.30)
            seg.set_fill(color, opacity).set_stroke(color, 1.2, opacity=0.8)
            seg.move_to([x0 + 2.0, y, 0])
            return seg

        def track(y):
            line = Line([x0, y, 0], [x1, y, 0])
            line.set_stroke(GREY, 2.0)
            return line

        # 第一行：2 秒演完 + 2 秒静止
        ay, by = 1.70, -0.75
        a_strip, b_strip = 2.55, 0.10
        a_track, b_track = track(ay), track(by)

        seg_a1 = strip(a_strip, AMBER, 0.55)
        seg_a2 = strip(a_strip, "#4a5168", 0.22)
        seg_a2.shift(RIGHT * 4.0)
        seg_b1 = strip(b_strip, MINT, 0.55)
        seg_b2 = strip(b_strip, MINT, 0.55).shift(RIGHT * 4.0)

        lab_a1 = Text("run_time = 2", font=MONO, font_size=15, color=AMBER)
        lab_a1.move_to([-5.55, ay + 0.16, 0])
        lab_a2 = Text("+ wait(2)", font=MONO, font_size=15, color=DIM)
        lab_a2.move_to([-5.55, ay - 0.18, 0])
        lab_b = Text("run_time = 4", font=MONO, font_size=15, color=MINT)
        lab_b.move_to([-5.55, by, 0])

        tag_a1 = tag("运动", "2s", AMBER).move_to([x0 + 2.0, a_strip - 0.30, 0])
        tag_a2 = tag("静止", "2s", DIM).move_to([x0 + 6.0, a_strip - 0.30, 0])
        tag_b = tag("一直在动", "4s", MINT).move_to([x0 + 4.0, b_strip - 0.34, 0])

        sq_a = Square(0.55, fill_color=AMBER, fill_opacity=0.92, stroke_width=0)
        sq_a.move_to([x0 + 0.30, ay, 0])
        sq_b = Square(0.55, fill_color=MINT, fill_opacity=0.92, stroke_width=0)
        sq_b.move_to([x0 + 0.30, by, 0])

        # 底部一条共用时间轴：两条色带的长度都按它来读
        ruler = Line([x0, -2.30, 0], [x1, -2.30, 0])
        ruler.set_stroke("#4a5168", 1.6)
        ticks = VGroup(*[
            VGroup(
                Line([x0 + k * 2.0, -2.40, 0], [x0 + k * 2.0, -2.20, 0])
                .set_stroke("#5a6382", 1.6),
                Text("%ds" % k, font=MONO, font_size=14, color=DIM)
                .move_to([x0 + k * 2.0, -2.60, 0]),
            ) for k in range(5)])
        self.add(a_track, b_track, lab_a1, lab_a2, lab_b,
                 tag_a1, tag_a2, tag_b, sq_a, sq_b, ruler, ticks)

        # 前两秒：两行都在走，A 的条走到一半，B 的条也走到一半
        self.play(
            sq_a.animate(run_time=2, rate_func=linear).shift(RIGHT * travel),
            sq_b.animate(run_time=2, rate_func=linear).shift(RIGHT * travel / 2),
            GrowFromEdge(seg_a1, LEFT, run_time=2),
            GrowFromEdge(seg_b1, LEFT, run_time=2),
        )
        # 后两秒：A 停在原地，只有条在长；B 继续走
        self.play(
            sq_b.animate(run_time=2, rate_func=linear).shift(RIGHT * travel / 2),
            GrowFromEdge(seg_a2, LEFT, run_time=2),
            GrowFromEdge(seg_b2, LEFT, run_time=2),
        )
        self.play(FadeIn(foot("A 的后两秒画面是死的，B 把四秒全给了动作")),
                  run_time=0.4)
        self.wait(1.4)
