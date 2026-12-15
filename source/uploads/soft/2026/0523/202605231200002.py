# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> TwistSquare

from manim import *
import numpy as np
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
class TwistAnimation(Animation):
    def __init__(self, mobject, angle=PI, strength=1.0, **kwargs):
        self.base = mobject.get_all_points().copy()
        super().__init__(mobject, **kwargs)
        self.angle = angle
        self.strength = strength
    def interpolate_mobject(self, alpha):
        new = self.base.copy()
        for k, p in enumerate(self.base):
            r = np.linalg.norm(p[:2])
            th = alpha * self.angle * self.strength * max(0.0, 1 - r / 4.5)
            c, s = np.cos(th), np.sin(th)
            new[k, 0] = p[0] * c - p[1] * s
            new[k, 1] = p[0] * s + p[1] * c
        self.mobject.set_points(new)
class TwistSquare(Scene):
    def construct(self):
        self.add(head("旋转扭曲：按半径改变扭转角", "TwistAnimation / set_points"))
        sq = Square(side_length=4.2, color=BLUE).set_fill(BLUE, opacity=0.3).set_stroke(width=5)
        self.add(sq)
        self.play(TwistAnimation(sq, angle=PI, strength=1.0, run_time=4.4))
        self.play(FadeIn(foot("离中心越远扭转角越小，形成非刚性形变")), run_time=0.4)
        self.wait(1.2)
