# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> RotationCenterDemo

from manim import *


def head(cn, en):
    t = Text(cn, font="STLiti", font_size=28).to_edge(UP, buff=0.35)
    s = Text(en, font="Consolas", font_size=18, color=YELLOW).next_to(t, DOWN, buff=0.12)
    return VGroup(t, s)


def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN, buff=0.35)


class RotationCenterDemo(Scene):
    def construct(self):
        self.camera.background_color = "#0f1418"
        self.add(head("旋转中心怎么指定", "Rotate(mob, angle, about_point=...)"))

        # 参考原点（右侧例子围绕它转）
        origin = Dot(ORIGIN, radius=0.06, color=YELLOW)
        origin_lab = MathTex("O", font_size=30, color=YELLOW).next_to(origin, DOWN, buff=0.12)

        # 左：不指定 about_point —— 绕自身中心就地转，位置不变
        left_lab = Text("默认：绕自身中心", font="STLiti", font_size=22, color=BLUE_B)
        left_lab.move_to(LEFT * 3.4 + UP * 1.9)
        sq_self = Square(side_length=1.3, color=BLUE, fill_opacity=0.22)
        sq_self.move_to(LEFT * 3.4 + DOWN * 0.5)
        center_dot = Dot(sq_self.get_center(), radius=0.05, color=BLUE_B)

        # 右：about_point=ORIGIN —— 绕公共原点画大弧，位置整体搬走
        right_lab = Text("about_point=O：绕原点", font="STLiti", font_size=22, color=GREEN_B)
        right_lab.move_to(RIGHT * 2.6 + UP * 1.9)
        sq_origin = Square(side_length=1.3, color=GREEN, fill_opacity=0.22)
        sq_origin.move_to(RIGHT * 2.8 + DOWN * 0.6)
        arc_hint = Arc(radius=2.86, start_angle=-0.2116,
                       angle=-PI / 4, color=GREEN_E, stroke_width=2, stroke_opacity=0.7)

        self.play(FadeIn(left_lab), FadeIn(right_lab), FadeIn(origin), FadeIn(origin_lab), run_time=0.9)
        self.play(Create(sq_self), Create(sq_origin), FadeIn(center_dot), run_time=1.2)
        self.wait(0.4)

        note = foot("同一角度：左边原地转，右边绕着 O 画大弧搬家")
        self.play(FadeIn(note, run_time=0.4))

        self.play(
            Rotate(sq_self, PI / 2),
            Rotate(sq_origin, -PI / 4, about_point=ORIGIN),
            Create(arc_hint),
            run_time=2.4,
        )
        self.wait(1.6)
