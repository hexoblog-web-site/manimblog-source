# -*- coding: utf-8 -*-
# 涟漪扩散 · 示例三：多色涟漪
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> MultiColorRippleExample

from manim import *
import numpy as np

class RippleEffect(Animation):
    """涟漪扩散特效：多个同心圆从中心向外扩散，带发光与脉冲。"""
    def __init__(self, mobject, num_ripples=5, max_radius=3.0, min_radius=0.1,
                 ripple_speed=1.0, color=BLUE, fade_out=True, glow_num=3,
                 glow_width=5, pulse_frequency=2.0, **kwargs):
        super().__init__(mobject, **kwargs)
        self.num_ripples = num_ripples
        self.max_radius = max_radius
        self.min_radius = min_radius
        self.ripple_speed = ripple_speed
        self.fade_out = fade_out
        self.glow_num = glow_num
        self.glow_width = glow_width
        self.pulse_frequency = pulse_frequency
        # 支持单色与多色两种模式
        if isinstance(color, (list, tuple)):
            self.colors = list(color)
            self.use_multiple_colors = True
        else:
            self.colors = [color]
            self.use_multiple_colors = False
        # 预创建所有圆环与发光层
        self.ripples = []
        self.glow_layers = []
        for i in range(num_ripples):
            rc = (self.colors[i % len(self.colors)]
                  if self.use_multiple_colors else self.colors[0])
            circle = Circle(radius=min_radius, stroke_color=rc,
                            stroke_width=2, fill_opacity=0)
            circle.move_to(mobject.get_center())
            self.ripples.append(circle)
            glow_group = [circle.copy() for _ in range(glow_num)]
            self.glow_layers.append(glow_group)

    def interpolate_mobject(self, alpha):
        """每帧按进度 alpha 更新每个圆环的半径与透明度。"""
        time_alpha = alpha * self.ripple_speed
        for ripple, glow_group in zip(self.ripples, self.glow_layers):
            i = self.ripples.index(ripple)
            rc = (self.colors[i % len(self.colors)]
                  if self.use_multiple_colors else self.colors[0])
            phase_offset = i / self.num_ripples
            ripple_time = (time_alpha + phase_offset) % 1
            radius = interpolate(self.min_radius, self.max_radius, ripple_time)
            opacity = (np.sin(ripple_time * PI) * 0.8
                       if self.fade_out else 0.8)
            pulse = np.sin(ripple_time * self.pulse_frequency * 2 * PI) * 0.2
            opacity = max(0, opacity + pulse)
            new_ripple = Circle(radius=radius, stroke_color=rc, stroke_width=2,
                                stroke_opacity=opacity, fill_opacity=0)
            new_ripple.move_to(self.mobject.get_center())
            ripple.become(new_ripple)
            for j, glow in enumerate(glow_group):
                phase = j / self.glow_num
                glow.become(new_ripple.copy())
                glow.set_stroke(
                    width=self.glow_width * (1 - phase) + 1,
                    color=rc,
                    opacity=opacity * 0.3 * (1 - phase),
                )


class MultiColorRippleExample(Scene):
    """示例三：多色涟漪——同一中心向外扩散的彩虹色涟漪。"""
    def construct(self):
        center_dot = Dot(color=YELLOW)
        self.add(center_dot)
        effect = RippleEffect(
            center_dot, num_ripples=8, max_radius=4.0, min_radius=0.1,
            ripple_speed=1.5, color=[BLUE, RED, GREEN, YELLOW, ORANGE],
            glow_num=5, glow_width=8, pulse_frequency=3.0,
        )
        for ripple, glow_group in zip(effect.ripples, effect.glow_layers):
            self.add(ripple)
            for glow in glow_group:
                self.add(glow)
        self.play(effect, run_time=5)
        self.wait()
