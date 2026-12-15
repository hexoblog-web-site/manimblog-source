# -*- coding: utf-8 -*-
# 065 支0：next_section 基本用法——给渲染器划出三段边界
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> SectionBasics

from manim import *


class SectionBasics(Scene):
    """next_section 本身不产生画面、不插入时间，只给文件写入器一个可切分的边
    界。真正的动画仍是普通的 play/wait。"""

    def construct(self):
        title = Text("next_section 只是划边界", font="STLiti", font_size=34)
        title.to_edge(UP, buff=0.5)

        # 底部三段指示条
        names = ["part1", "part2", "part3"]
        chips = VGroup()
        for n in names:
            box = RoundedRectangle(corner_radius=0.12, width=2.1, height=0.72,
                                   stroke_color=GREY_B, stroke_width=2)
            box.set_fill(BLACK, opacity=0)
            label = Text(n, font="Consolas", font_size=22, color=GREY_A)
            chips.add(VGroup(box, label))
        for c in chips:
            c[1].move_to(c[0])
        chips.arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.55)

        note = Text("边界之间放普通 play", font="STLiti", font_size=24, color=GREY_B)
        note.next_to(chips, UP, buff=0.35)

        self.play(Write(title), run_time=0.8)
        self.play(FadeIn(chips, shift=UP * 0.2), FadeIn(note), run_time=0.8)
        self.wait(0.5)

        # ---- part1：画圆 ----
        self.next_section("part1")
        hi1 = chips[0][0].copy().set_stroke(YELLOW, width=3).set_fill(YELLOW, 0.16)
        circle = Circle(radius=0.9, color=BLUE).shift(UP * 0.35)
        self.play(FadeIn(hi1), chips[0][1].animate.set_color(YELLOW), run_time=0.4)
        self.play(Create(circle), run_time=1.2)
        self.wait(0.4)

        # ---- part2：平移 ----
        self.next_section("part2")
        hi2 = chips[1][0].copy().set_stroke(GREEN, width=3).set_fill(GREEN, 0.16)
        self.play(FadeOut(hi1), chips[0][1].animate.set_color(GREY_A), run_time=0.3)
        self.play(FadeIn(hi2), chips[1][1].animate.set_color(GREEN), run_time=0.4)
        self.play(circle.animate.shift(RIGHT * 2.2), run_time=1.2)
        self.wait(0.4)

        # ---- part3：变色 ----
        self.next_section("part3")
        hi3 = chips[2][0].copy().set_stroke(ORANGE, width=3).set_fill(ORANGE, 0.16)
        self.play(FadeOut(hi2), chips[1][1].animate.set_color(GREY_A), run_time=0.3)
        self.play(FadeIn(hi3), chips[2][1].animate.set_color(ORANGE), run_time=0.4)
        self.play(circle.animate.set_color(ORANGE), run_time=1.2)

        tip = Text("段内照常 play，段间调 next_section", font="STLiti",
                   font_size=24, color=ORANGE)
        tip.next_to(note, UP, buff=0.25)
        self.play(FadeIn(tip), run_time=0.6)
        self.wait(2.4)
