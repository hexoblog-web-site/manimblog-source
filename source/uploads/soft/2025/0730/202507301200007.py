# -*- coding: utf-8 -*-
# Rotate 的转心：about_edge 传了也无效，绕角点必须显式给 about_point
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> RotateDemo

from manim import *


class RotateDemo(Scene):
    def construct(self):
        title = Text("Rotate：到底绕着谁转", font_size=34)
        title.to_edge(UP, buff=0.35)
        title.add_background_rectangle(opacity=0.85, buff=0.12)
        self.play(Write(title))
        self.bring_to_front(title)

        base = LEFT * 3.3 + UP * 0.1
        # 黄色走默认（绕自身中心），青色传 about_edge=UL：参数不同，路径却应完全一致
        t_center = Triangle(stroke_width=11).set_stroke(YELLOW, opacity=0.55)
        t_center.move_to(base)
        t_edge = Triangle(color=TEAL, stroke_width=3).move_to(base)
        dot_c = Dot(base, radius=0.08, color=GREY_B)

        # 红色显式绕左下角，位置会明显跑掉
        t_corner = Triangle(color=RED, stroke_width=5)
        t_corner.move_to([3.9, -0.6, 0])
        corner = t_corner.get_corner(DOWN + LEFT)
        dot_k = Dot(corner, radius=0.11, color=RED)

        self.play(Create(t_center), Create(t_edge), Create(t_corner), run_time=1.0)
        self.play(FadeIn(dot_c), FadeIn(dot_k), run_time=0.5)

        l1 = Text("默认：绕中心转", font_size=22, color=YELLOW)
        l1.move_to([-3.3, -1.45, 0])
        l2 = Text("about_edge=UL：一模一样", font_size=22, color=TEAL)
        l2.move_to([-3.3, -1.95, 0])
        l3 = Text("about_point=左下角：边转边挪", font_size=22, color=RED)
        l3.move_to([3.5, -2.4, 0])
        self.play(Write(l1), Write(l2), Write(l3), run_time=0.9)

        # 两支同时转 90°：若 about_edge 生效，青色早该甩到别处
        self.play(
            Rotate(t_center, PI / 2),
            Rotate(t_edge, PI / 2, about_edge=UL),
            Rotate(t_corner, PI / 2, about_point=corner),
            run_time=2.2,
        )
        self.wait(0.6)

        note = Text("黄线粗、青线细，两条边严丝合缝——about_edge 根本没参与计算",
                    font_size=22, color=GREY_B)
        note.to_edge(DOWN, buff=0.45)
        self.play(Write(note), run_time=1.0)
        self.wait(1.6)
