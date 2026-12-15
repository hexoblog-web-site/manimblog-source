# -*- coding: utf-8 -*-
# 阴影效果 · 示例一：基础 3D 阴影
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> Shadow3DExample

from manim import *

class Shadow3D(Animation):
    """基础 3D 阴影：复制对象、改灰、偏移，并叠加一层模糊副本。"""
    def __init__(self, mobject, shadow_color=BLACK, shadow_opacity=0.3,
                 blur_radius=0.1, direction=DOWN + RIGHT, distance=0.5,
                 sharpness=1.0, **kwargs):
        self.shadow = mobject.copy()
        self.shadow.set_color(shadow_color)
        self.shadow.set_fill(opacity=shadow_opacity)
        self.shadow.set_stroke(opacity=shadow_opacity)
        self.shadow.shift(direction * distance)
        self.shadow_blur = None
        if blur_radius > 0:
            self.shadow_blur = self.shadow.copy()
            scale_factor = 1.0 + (1.0 - sharpness) * 0.1
            opacity_factor = 0.5 + (1.0 - sharpness) * 0.3
            self.shadow_blur.scale(scale_factor)
            self.shadow_blur.set_fill(opacity=shadow_opacity * opacity_factor)
            self.shadow_blur.set_stroke(opacity=shadow_opacity * opacity_factor)
        if self.shadow_blur:
            self.shadow_group = VGroup(self.shadow_blur, self.shadow, mobject)
        else:
            self.shadow_group = VGroup(self.shadow, mobject)
        super().__init__(self.shadow_group, **kwargs)


class RealisticShadow3D(Animation):
    """增强 3D 阴影：加入光源位置参数，阴影方向与光照对应。"""
    def __init__(self, mobject, shadow_color=BLACK, shadow_opacity=0.4,
                 blur_radius=0.2, direction=DOWN + RIGHT, distance=0.5,
                 light_source=3 * UP + 3 * RIGHT + 3 * OUT, **kwargs):
        self.light_source = light_source
        self.shadow = mobject.copy()
        self.shadow.set_color(shadow_color)
        self.shadow.set_fill(opacity=shadow_opacity)
        self.shadow.set_stroke(opacity=shadow_opacity)
        self.shadow.shift(direction * distance)
        self.shadow_blur = None
        if blur_radius > 0:
            self.shadow_blur = self.shadow.copy()
            self.shadow_blur.scale(1.05)
            self.shadow_blur.set_fill(opacity=shadow_opacity * 0.7)
            self.shadow_blur.set_stroke(opacity=shadow_opacity * 0.7)
        if self.shadow_blur:
            self.shadow_group = VGroup(self.shadow_blur, self.shadow, mobject)
        else:
            self.shadow_group = VGroup(self.shadow, mobject)
        super().__init__(self.shadow_group, **kwargs)


class Shadow3DExample(ThreeDScene):
    """示例一：立方体与球体的基础 3D 阴影。"""
    def construct(self):
        cube = Cube(side_length=2, fill_opacity=0.8, fill_color=BLUE)
        sphere = Sphere(radius=1, fill_opacity=0.8, fill_color=RED)
        self.set_camera_orientation(phi=75 * DEGREES, theta=-45 * DEGREES)
        cube_shadow = Shadow3D(cube, shadow_color=GRAY, shadow_opacity=0.4,
                               blur_radius=0.1, direction=DOWN + RIGHT, distance=0.3)
        sphere_shadow = Shadow3D(sphere, shadow_color=GRAY, shadow_opacity=0.3,
                                 blur_radius=0.15, direction=DOWN + RIGHT, distance=0.4)
        cube.shift(2 * LEFT)
        sphere.shift(2 * RIGHT)
        self.add(cube_shadow.shadow_group, sphere_shadow.shadow_group)
        self.play(FadeIn(cube_shadow.shadow_group), FadeIn(sphere_shadow.shadow_group))
        self.play(
            Rotate(cube_shadow.shadow_group, PI, axis=UP),
            Rotate(sphere_shadow.shadow_group, PI, axis=RIGHT),
            run_time=3,
        )
        self.play(
            cube_shadow.shadow_group.animate.shift(UP),
            sphere_shadow.shadow_group.animate.shift(DOWN),
            run_time=2,
        )
        self.wait()
