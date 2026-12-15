# -*- coding: utf-8 -*-
# 065 支3：skip_animations=True 的坑——主视频里也没这段
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> SkipPitfall

from manim import *


class SkipPitfall(Scene):
    """next_section(..., skip_animations=True) 不是「这段不单独出片」，
    而是该段动画连主视频都不渲染：主视频变短、section 序号还会跳号。"""

    def construct(self):
        title = Text("skip_animations 不是「不导出」", font="STLiti", font_size=32)
        title.to_edge(UP, buff=0.45)
        sub = Text("是本段动画直接不渲染", font="STLiti", font_size=24, color=RED)
        sub.next_to(title, DOWN, buff=0.2)
        self.play(Write(title), FadeIn(sub), run_time=0.9)

        # 两个 section 卡片
        def sec(name, note, color, strike=False):
            box = RoundedRectangle(corner_radius=0.12, width=3.7, height=1.05,
                                   stroke_color=color, stroke_width=2)
            box.set_fill(color, 0.08)
            t1 = Text(name, font="Consolas", font_size=19, color=color)
            t2 = Text(note, font="Consolas", font_size=18, color=GREY_A)
            g = VGroup(box, t1, t2)
            t1.move_to(box).shift(UP * 0.22)
            t2.move_to(box).shift(DOWN * 0.24)
            if strike:
                ln = Line(box.get_left() + RIGHT * 0.25, box.get_right() + LEFT * 0.25,
                          color=RED, stroke_width=3)
                g.add(ln)
            return g

        s0 = sec("skipped", "Create(Square)", RED, strike=True)
        s1 = sec("kept", "Create(Circle)", GREEN)
        pair = VGroup(s0, s1).arrange(RIGHT, buff=0.6).shift(UP * 0.85)
        self.play(FadeIn(pair, shift=UP * 0.2), run_time=0.8)
        self.wait(0.6)

        # 时长对比
        def bar(value_w, color):
            bg = Rectangle(width=6.0, height=0.4, stroke_color=GREY_D, stroke_width=1)
            bg.set_fill(BLACK, opacity=0)
            fg = bg.copy().set_fill(color, 0.62).set_stroke(color, 0)
            fg.stretch_to_fit_width(value_w).align_to(bg, LEFT)
            return VGroup(bg, fg)

        lbl_full = Text("no skip: 1.07s", font="Consolas", font_size=17, color=BLUE)
        lbl_short = Text("with skip: 0.53s", font="Consolas", font_size=17, color=RED)

        g_full = VGroup(bar(6.0, BLUE), lbl_full).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        g_short = VGroup(bar(2.95, RED), lbl_short).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        g_all = VGroup(g_full, g_short).arrange(DOWN, aligned_edge=LEFT, buff=0.42)
        g_all.next_to(pair, DOWN, buff=0.5).align_to(pair, LEFT).shift(RIGHT * 0.15)

        self.play(FadeIn(g_all[0]), run_time=0.7)
        self.play(FadeIn(g_all[1]), run_time=0.7)
        self.wait(0.8)

        # 序号跳号
        idx = Text("section 序号从 0000 跳到 0001", font="STLiti",
                   font_size=22, color=ORANGE)
        idx.next_to(g_all, DOWN, buff=0.42).align_to(g_all, LEFT)
        self.play(FadeIn(idx, shift=DOWN * 0.12), run_time=0.7)
        self.wait(2.4)
