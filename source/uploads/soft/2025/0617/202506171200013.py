# -*- coding: utf-8 -*-
"""152-4 实证：重做圆规联动，updater 跟随笔芯，结束后清掉更新器。"""
from manim import *


class CompassRedo(Scene):
    def construct(self):
        title = Text("圆规联动：只动笔芯，虚线和弧自己跟",
                     font_size=29, color=WHITE)
        title.to_edge(UP, buff=0.38)

        p1 = np.array([-2.6, -0.5, 0.0])
        p2 = np.array([-2.6, 0.7, 0.0])
        r = float(np.linalg.norm(p2 - p1))

        needle = Dot(point=p1, color=RED, radius=0.10)
        pen = Dot(point=p2, color=GREEN_B, radius=0.10)
        link = DashedLine(p1, p2, color=GREY_B, stroke_width=2)
        arc = ArcBetweenPoints(p2, p2, color=GREEN_B, stroke_width=4)

        link.add_updater(
            lambda z: z.become(DashedLine(needle.get_center(),
                                          pen.get_center(),
                                          color=GREY_B, stroke_width=2))
        )
        arc.add_updater(
            lambda z: z.become(ArcBetweenPoints(
                p2, pen.get_center(), radius=r,
                color=GREEN_B, stroke_width=4))
        )

        cap = Text("针不动 · 笔芯绕针转 · 虚线和弧由 updater 每帧重算",
                   font_size=18, color=GREY_A)
        cap.move_to([0, -2.85, 0])

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(needle), FadeIn(pen),
                  FadeIn(link), FadeIn(arc), FadeIn(cap), run_time=0.8)
        self.wait(0.3)

        self.play(Rotate(pen, angle=PI, about_point=p1,
                         axis=OUT, rate_func=linear), run_time=2.2)
        self.wait(0.4)

        # 清理后弧线定格，再移动笔芯它也不会跟着变
        arc.clear_updaters()
        link.clear_updaters()
        self.play(pen.animate.move_to([0, 1.8, 0]), run_time=0.8)
        done = Text("clear_updaters() 之后，弧线留在原地不再更新",
                    font_size=19, color=ORANGE)
        done.move_to([0, -2.25, 0])
        self.play(FadeIn(done), run_time=0.6)
        self.wait(0.8)
