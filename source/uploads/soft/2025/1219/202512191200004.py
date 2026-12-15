# -*- coding: utf-8 -*-
# 原文《195.Manim边学边做-水波纹怎么实现》只给出了 WaterRipple(Animation) 类骨架：
# 没有 interpolate_mobject 实现，也没有 Scene 子类，因此既无法执行也无法渲染。
# 本文件由工程师补写：保留原类名与全部参数语义，补齐波纹生成逻辑和最小演示场景。
# 注意：这是补写的演示场景，不等同于文章原意，详见《Manim资源生成说明.md》。
from manim import *


class WaterRipple:
    """原参数：num_ripples / max_outer_radius / min_inner_radius / wave_speed / color / fade_out。"""

    def __init__(
        self, num_ripples=5, max_outer_radius=3, min_inner_radius=1,
        wave_speed=1.0, color=BLUE, fade_out=True, **kwargs
    ):
        self.num_ripples = num_ripples
        self.max_outer_radius = max_outer_radius
        self.min_inner_radius = min_inner_radius
        self.wave_speed = wave_speed
        self.fade_out = fade_out
        self.colors = color if isinstance(color, list) else [color] * num_ripples

    def rings(self, center, t):
        group = VGroup()
        for i in range(self.num_ripples):
            phase = max(0.001, min(1.0, t * self.wave_speed - i * 0.12))
            radius = self.min_inner_radius + (self.max_outer_radius - self.min_inner_radius) * phase
            ring = Circle(radius=radius, color=self.colors[i % len(self.colors)], stroke_width=2)
            ring.set_stroke(opacity=(1 - phase) if self.fade_out else 1)
            ring.move_to(center)
            group.add(ring)
        return group


class WaterRippleDemo(Scene):
    def construct(self):
        center = Dot(color=BLUE).scale(1.2)
        effect = WaterRipple(num_ripples=5, max_outer_radius=3, min_inner_radius=0.15)
        t = ValueTracker(0)
        rings = always_redraw(lambda: effect.rings(center.get_center(), t.get_value()))
        self.add(center, rings)
        self.play(t.animate.set_value(1.5), run_time=3)
        self.wait(0.5)
