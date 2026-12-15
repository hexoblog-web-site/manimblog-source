# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> CircleSurround

from manim import *
class CircleSurround(Scene):
    """3.4 surround(mobject, buffer_factor=...) 让圆恰好环绕指定图形。
    buffer_factor >= 1 时圆在图形外部，< 1 时圆缩进到图形内部。
    关键：surround 原地修改并返回这个圆，必须接住返回值再加入场景，
    写成 Circle().surround(obj) 而不接返回值，画面上就什么圆都没有。
    """
    def construct(self):
        title = Text("用圆环绕图形 surround", font="STLiti", font_size=32).to_edge(UP)
        self.play(Write(title), run_time=0.8)
        star = Star(color=BLUE)
        c_star = Circle(color=YELLOW).surround(star, buffer_factor=1.2)
        cross = VGroup(Line(UP / 2, DOWN / 2, color=GREEN),
                       Line(LEFT / 2, RIGHT / 2, color=GREEN))
        c_cross = Circle(color=YELLOW).surround(cross)
        tri = Triangle(color=RED)
        c_tri = Circle(color=YELLOW).surround(tri, buffer_factor=0.6)
        groups = VGroup(
            VGroup(star, c_star),
            VGroup(cross, c_cross),
            VGroup(tri, c_tri),
        ).arrange(RIGHT, buff=1.6)
        caps = VGroup(
            Text("buffer 1.2 外部", font="STLiti", font_size=22),
            Text("buffer 默认 1.2", font="STLiti", font_size=22),
            Text("buffer 0.6 内部", font="STLiti", font_size=22),
        )
        for cap, g in zip(caps, groups):
            cap.next_to(g, DOWN, buff=0.45)
        self.play(LaggedStart(*[FadeIn(g) for g in groups], lag_ratio=0.35),
                  run_time=2.2)
        self.play(FadeIn(caps), run_time=0.6)
        self.wait(2.6)
