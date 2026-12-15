# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> RateCustom

from manim import *
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
class RateCustom(Scene):
    def construct(self):
        self.add(head("速率曲线：自定义函数", "rate_func = t ** 3"))
        axes = Axes(x_range=[0, 1, 0.25], y_range=[0, 1, 0.25], x_length=5, y_length=4,
                    axis_config={"color": GREY_B}).shift(LEFT * 3)
        g1 = axes.plot(lambda t: t, color=BLUE)
        g2 = axes.plot(lambda t: t**3, color=YELLOW)
        self.add(axes, g1, g2)
        d = Dot(color=RED, radius=0.16).shift(RIGHT * 3 + DOWN * 1.5)
        self.add(d)
        self.play(d.animate(rate_func=lambda t: t**3).shift(UP * 3), run_time=4.2)
        self.play(FadeIn(foot("t 的三次幂：起步极慢，末段突然加速")), run_time=0.4)
        self.wait(1.4)
