# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> RippleDemo

from manim import *
import numpy as np
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
class WaterRipple(Animation):
    """自定义动画：多组 Annulus 圆环由内向外扩散并淡出。"""
    def __init__(self, mobject, num_ripples=5, max_outer_radius=3.0,
                 colors=None, **kwargs):
        self.num_ripples = num_ripples
        self.max_outer_radius = max_outer_radius
        self.colors = colors or [BLUE, TEAL, GREEN, YELLOW, RED]
        self.ripples = VGroup(*[
            Annulus(inner_radius=0.02, outer_radius=0.05,
                    color=self.colors[i % len(self.colors)]).set_stroke(
                    self.colors[i % len(self.colors)], width=4)
            for i in range(num_ripples)])
        super().__init__(mobject, **kwargs)
    def interpolate_mobject(self, alpha):
        for i, r in enumerate(self.ripples):
            prog = (alpha + i / self.num_ripples) % 1.0
            outer = max(0.06, prog * self.max_outer_radius)
            inner = max(0.01, outer - 0.16)
            col = self.colors[i % len(self.colors)]
            r.become(Annulus(inner_radius=inner, outer_radius=outer,
                             color=col).set_stroke(col, width=4, opacity=1 - prog))
class RippleDemo(Scene):
    def construct(self):
        self.add(head("水波纹：圆环逐层扩散", "WaterRipple / Annulus"))
        dot = Dot(ORIGIN, color=BLUE, radius=0.13)
        self.add(dot)
        eff = WaterRipple(dot, num_ripples=5, max_outer_radius=3.2,
                          colors=[BLUE, TEAL, GREEN, YELLOW, RED], run_time=4.2)
        self.add(eff.ripples)
        self.play(eff, run_time=4.2)
        self.play(FadeIn(foot("每组波纹错开相位，半径随 alpha 增大、透明度递减")), run_time=0.4)
        self.wait(1.4)
