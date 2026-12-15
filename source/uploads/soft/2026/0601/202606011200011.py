# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> RateCurve

from manim import *
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
class RateCurve(Scene):
    def construct(self):
        self.add(head("速率曲线：there_and_back 与 wiggle", "there_and_back / wiggle"))
        a = Square(side_length=1.3, color=BLUE).set_fill(BLUE, opacity=0.4).shift(LEFT * 2.5)
        b = Circle(radius=0.7, color=RED).set_fill(RED, opacity=0.4).shift(RIGHT * 2.5)
        self.add(a, b)
        self.play(a.animate(rate_func=there_and_back).shift(UP * 2), run_time=4.2)
        self.play(b.animate(rate_func=lambda t: wiggle(t, 6)).shift(UP * 1.2), run_time=1.0)
        self.play(FadeIn(foot("往复型速率函数适合强调，摆动型适合提示")), run_time=0.4)
        self.wait(1.0)
