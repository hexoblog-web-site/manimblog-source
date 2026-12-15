# -*- coding: utf-8 -*-
"""042 场景4：Arc 的方法——端点、圆心、局部弧与圆角矩形对照。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class ArcMethods(Scene):
    """get_start/get_end/get_arc_center/move_arc_center_to + pointwise_become_partial。"""

    def construct(self):
        title = VGroup(
            Text("弧的常用方法：", font=CN, font_size=30, color=BLUE_B),
            Text("get_start / get_end / get_arc_center", font=MONO,
                 font_size=16, color=YELLOW),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        # 左侧：一条弧 + 圆心 + 两端点，逐条标注
        c = LEFT * 3.6 + DOWN * 0.3
        arc = Arc(radius=1.7, start_angle=PI / 6, angle=PI * 1.15,
                  arc_center=c, color=BLUE_B, stroke_width=6)
        ps, pe = arc.get_start(), arc.get_end()
        center_dot = Dot(c, radius=0.09, color=YELLOW)
        ds = Dot(ps, radius=0.09, color=TEAL)
        de = Dot(pe, radius=0.09, color=RED_B)
        ls = DashedLine(c, ps, color=TEAL, stroke_width=2)
        le = DashedLine(c, pe, color=RED_B, stroke_width=2)
        self.play(Create(arc), FadeIn(center_dot), FadeIn(ls), FadeIn(le),
                  run_time=1.0)
        self.play(FadeIn(ds), FadeIn(de), run_time=0.4)

        lab_c = VGroup(
            Text("get_arc_center()", font=MONO, font_size=13, color=YELLOW),
            Text("圆心", font=CN, font_size=13, color=GREY_A),
        ).arrange(RIGHT, buff=0.08).next_to(center_dot, DOWN, buff=0.18)
        lab_s = VGroup(
            Text("get_start()", font=MONO, font_size=13, color=TEAL),
            Text("起点", font=CN, font_size=13, color=GREY_A),
        ).arrange(RIGHT, buff=0.08).next_to(ds, RIGHT, buff=0.16)
        lab_e = VGroup(
            Text("get_end()", font=MONO, font_size=13, color=RED_B),
            Text("终点", font=CN, font_size=13, color=GREY_A),
        ).arrange(RIGHT, buff=0.08).next_to(de, DOWN, buff=0.18)
        self.play(FadeIn(lab_c), FadeIn(lab_s), FadeIn(lab_e), run_time=0.5)

        # move_arc_center_to：整条弧连同端点一起平移
        self.play(arc.animate.move_arc_center_to(c + RIGHT * 0.6 + UP * 0.35),
                  center_dot.animate.shift(RIGHT * 0.6 + UP * 0.35),
                  ds.animate.shift(RIGHT * 0.6 + UP * 0.35),
                  de.animate.shift(RIGHT * 0.6 + UP * 0.35),
                  ls.animate.shift(RIGHT * 0.6 + UP * 0.35),
                  le.animate.shift(RIGHT * 0.6 + UP * 0.35),
                  lab_c.animate.shift(RIGHT * 0.6 + UP * 0.35),
                  lab_s.animate.shift(RIGHT * 0.6 + UP * 0.35),
                  lab_e.animate.shift(RIGHT * 0.6 + UP * 0.35),
                  run_time=1.0)
        mv = VGroup(
            Text("move_arc_center_to()", font=MONO, font_size=14, color=PURPLE_B),
            Text(" 平移整个弧", font=CN, font_size=15, color=GREY_A),
        ).arrange(RIGHT, buff=0.06).move_to(LEFT * 4.0 + DOWN * 2.75)
        self.play(FadeIn(mv), run_time=0.4)

        # 右上：pointwise_become_partial 逐段截取
        head = VGroup(
            Text("pointwise_become_partial", font=MONO, font_size=14, color=GREEN_B),
            Text("：逐段描绘", font=CN, font_size=17, color=GREY_A),
        ).arrange(RIGHT, buff=0.08).move_to(RIGHT * 3.4 + UP * 2.45)
        self.play(FadeIn(head), run_time=0.4)
        src = Arc(radius=1.0, angle=PI, color=GREEN_B, stroke_width=8)
        src.shift(RIGHT * 3.4 + UP * 0.95)
        parts = VGroup()
        for a0, a1, col in [(0, 0.25, BLUE_B), (0.25, 0.5, TEAL),
                            (0.5, 0.75, YELLOW), (0.75, 1.0, RED_B)]:
            seg = src.copy().pointwise_become_partial(src, a0, a1)
            seg.set_color(col)
            parts.add(seg)
        self.play(LaggedStart(*[Create(x) for x in parts], lag_ratio=0.25),
                  run_time=1.6)
        seg_note = VGroup(
            Text("0-0.25   0.25-0.5   0.5-0.75   0.75-1", font=MONO,
                 font_size=12, color=GREY_A),
        ).move_to(RIGHT * 3.4 + DOWN * 0.55)
        self.play(FadeIn(seg_note), run_time=0.4)

        # 右下：圆角矩形——圆角本质也是圆弧
        rh = VGroup(
            Text("RoundedRectangle", font=MONO, font_size=13, color=ORANGE),
            Text("：圆角也是圆弧", font=CN, font_size=16, color=GREY_A),
        ).arrange(RIGHT, buff=0.08).move_to(RIGHT * 3.4 + DOWN * 1.25)
        r1 = RoundedRectangle(width=2.0, height=1.0, corner_radius=0.1,
                              color=ORANGE, stroke_width=4)
        r2 = RoundedRectangle(width=2.0, height=1.0, corner_radius=0.45,
                              color=GREEN_B, stroke_width=4)
        r1.move_to(RIGHT * 2.35 + DOWN * 2.25)
        r2.move_to(RIGHT * 4.55 + DOWN * 2.25)
        self.play(FadeIn(rh), Create(r1), Create(r2), run_time=0.9)
        rr_lab = VGroup(
            Text("corner_radius=0.1", font=MONO, font_size=11, color=ORANGE),
            Text("  /  ", font=MONO, font_size=11, color=GREY_A),
            Text("0.45", font=MONO, font_size=11, color=GREEN_B),
        ).arrange(RIGHT, buff=0.04).move_to(RIGHT * 3.4 + DOWN * 3.15)
        self.play(FadeIn(rr_lab), run_time=0.4)
        self.wait(2.0)
