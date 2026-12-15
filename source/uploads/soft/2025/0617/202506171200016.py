# -*- coding: utf-8 -*-
"""152-5 实证：clear_updaters / suspend_updating / resume_updating 的差别。"""
from manim import *


class ClearAndSuspend(Scene):
    def construct(self):
        title = Text("三种“让 updater 停下”的方式",
                     font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.38)

        driver = Dot(radius=0.14, color=BLUE).move_to([-3.4, 1.15, 0])

        def make_follower(color, label, y):
            s = Square(side_length=0.6, color=color, stroke_width=4,
                       fill_color=color, fill_opacity=0.2)
            s.move_to([-1.2, y, 0])
            t = Text(label, font_size=18, color=color)
            t.move_to([1.6, y, 0])
            return s, t

        sa, ta = make_follower(GREEN_B, "clear_updaters() 后不再跟随", 1.15)
        sb, tb = make_follower(ORANGE, "suspend → resume 会重新跟随", -0.55)
        sa.add_updater(lambda m: m.move_to(driver.get_center() + RIGHT * 2.2))
        sb.add_updater(lambda m: m.move_to(driver.get_center() + RIGHT * 2.2))

        note = Text("蓝点动一次，看两个方块谁还在跟",
                    font_size=19, color=GREY_A)
        note.move_to([0, -2.15, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(driver), FadeIn(sa), FadeIn(ta),
                  FadeIn(sb), FadeIn(tb), FadeIn(note), run_time=0.8)
        self.play(driver.animate.move_to([-3.4, 0.30, 0]), run_time=1.0)

        sa.clear_updaters()
        sb.suspend_updating()
        cap1 = Text("现在：绿色被清除，橙色只是暂停",
                    font_size=18, color=GREY_B)
        cap1.move_to([0, -2.75, 0])
        self.play(FadeIn(cap1), run_time=0.5)

        self.play(driver.animate.move_to([-3.4, -1.25, 0]), run_time=1.0)
        sb.resume_updating()
        self.play(driver.animate.move_to([-3.4, -0.20, 0]), run_time=1.0)

        end = Text("橙色回到跟随位置，绿色停在半路",
                   font_size=19, color=GREEN_B)
        end.move_to([0, -3.30, 0])
        self.play(FadeIn(end), run_time=0.6)
        self.wait(0.9)
