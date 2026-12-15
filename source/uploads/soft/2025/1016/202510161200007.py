# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> VertexSlowMotion

from manim import *


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=30).to_edge(UP, buff=0.38)
    s = Text(en, font="Consolas", font_size=19, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


class VertexSlowMotion(Scene):
    def construct(self):
        self.add(head("抛物线顶点处放慢，让拐点站得住", "ChangeSpeed + MoveAlongPath"))

        axes = Axes(
            x_range=[-3, 3, 1], y_range=[-1, 5, 1],
            x_length=8.0, y_length=4.2,
            axis_config={"color": GREY_B, "include_numbers": True, "font_size": 20},
        ).shift(DOWN * 0.35)
        graph = axes.plot(lambda x: x ** 2, x_range=[-2, 2], color=BLUE).set_stroke(width=6)
        dot = Dot(axes.c2p(-2, 4), radius=0.15, color=YELLOW)
        mark = DashedLine(axes.c2p(0, -1), axes.c2p(0, 5), color=RED, stroke_width=2)
        v_lab = Text("顶点：0.15 倍速", font="STLiti", font_size=25, color=RED)
        v_lab.move_to(axes.c2p(0, 0)).shift(DOWN * 1.25)

        self.play(Create(axes), run_time=1.0)
        self.play(Create(graph), FadeIn(dot), run_time=1.0)
        self.play(FadeIn(mark), FadeIn(v_lab), run_time=0.4)

        # 进度 45%~60% 正好是顶点附近，speedinfo 把这两处压到 0.15 倍
        self.play(
            ChangeSpeed(
                MoveAlongPath(dot, graph, rate_func=linear),
                speedinfo={0: 1.5, 0.45: 0.15, 0.6: 0.15, 1: 1.5},
            ),
            run_time=5.4,
        )
        self.wait(1.0)
