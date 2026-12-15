# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> FreeFallChangeSpeed

from manim import *


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=30).to_edge(UP, buff=0.38)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


class FreeFallChangeSpeed(Scene):
    def construct(self):
        self.add(head("自由落体：同样 3.6 秒，快慢不一样", "ChangeSpeed(anim, speedinfo=...)"))

        left = Line(UP * 1.75, DOWN * 2.45, color=GREY_B).shift(LEFT * 3.2)
        right = left.copy().shift(RIGHT * 6.4)
        l_lab = Text("普通动画", font="STLiti", font_size=25).next_to(left, UP, buff=0.22)
        r_lab = Text("ChangeSpeed", font="STLiti", font_size=25, color=YELLOW).next_to(right, UP, buff=0.22)
        ball_l = Dot(left.get_start(), radius=0.15, color=GREY_A)
        ball_r = Dot(right.get_start(), radius=0.15, color=YELLOW)

        self.play(FadeIn(left), FadeIn(right), FadeIn(l_lab), FadeIn(r_lab), run_time=0.8)
        self.play(FadeIn(ball_l), FadeIn(ball_r), run_time=0.4)

        # 两条竖直路径，长度相同
        path_l = Line(ball_l.get_center(), left.get_end(), color=GREY_B)
        path_r = Line(ball_r.get_center(), right.get_end(), color=GREY_B)

        # 左球一路匀速到底；右球从 1 倍速起步、落到底时已是 3 倍速
        self.play(
            MoveAlongPath(ball_l, path_l, rate_func=linear),
            ChangeSpeed(
                MoveAlongPath(ball_r, path_r, rate_func=linear),
                speedinfo={0: 1.0, 1: 3.0},
            ),
            run_time=3.6,
        )

        note = Text("同样 3.6 秒：左边匀速落完，右边越落越快",
                    font="STLiti", font_size=25, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.3)
