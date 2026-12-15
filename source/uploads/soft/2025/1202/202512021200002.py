# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> MirrorReflectionDemo

from manim import *
import numpy as np

def symmetry_point(p1, p2, p):
    """计算点p关于由两点p1和p2确定的直线的对称点"""
    p1 = np.array(p1)
    p2 = np.array(p2)
    p = np.array(p)
    direction = p2 - p1
    vec_p1p = p - p1
    proj_length = np.dot(vec_p1p, direction) / np.dot(direction, direction)
    projection = p1 + proj_length * direction
    symmetric_point = 2 * projection - p
    return np.array([symmetric_point[0], symmetric_point[1], 0])

class MirrorReflection:
    """
    镜面反射管理器
    
    参数:
        mobject: 需要反射的原始对象
        mirror: 镜面直线（默认为水平线）
        reflect_opacity: 反射的填充不透明度因子 (0-1)
        reflect_stroke_opacity: 反射的描边不透明度因子 (0-1)
    """
    def __init__(
        self,
        mobject,
        mirror: Line = None,
        reflect_opacity=0.3,
        reflect_stroke_opacity=0.5,
    ):
        self.original = mobject
        self.mirror = mirror if mirror else Line(LEFT, RIGHT)
        self.reflect_opacity = reflect_opacity
        self.reflect_stroke_opacity = reflect_stroke_opacity
        
        # 创建反射对象
        self.reflection = mobject.copy()
        self._update_reflection_position()
        self.reflection.set_fill(opacity=self.reflect_opacity * mobject.get_fill_opacity())
        self.reflection.set_stroke(opacity=self.reflect_stroke_opacity * mobject.get_stroke_opacity())
        
        # 添加更新器以实现动态跟随
        self.reflection.add_updater(lambda m: self._update_reflection(m))
    
    def _update_reflection_position(self):
        """更新反射对象的位置（计算每个点的对称点）"""
        points = self.original.get_points()
        new_points = []
        p1, p2 = self.mirror.get_start(), self.mirror.get_end()
        for p in points:
            new_points.append(symmetry_point(p1, p2, p))
        self.reflection.set_points(new_points)
    
    def _update_reflection(self, reflection_mobject):
        """更新反射对象的属性（位置、透明度）"""
        temp_reflection = self.original.copy()
        reflection_mobject.become(temp_reflection)
        self._update_reflection_position()
        reflection_mobject.set_fill(
            opacity=self.reflect_opacity * self.original.get_fill_opacity()
        )
        reflection_mobject.set_stroke(
            opacity=self.reflect_stroke_opacity * self.original.get_stroke_opacity()
        )
    
    def get_reflection(self):
        """获取反射对象，用于添加到场景"""
        return self.reflection
class MirrorReflectionDemo(Scene):
    def construct(self):
        # 1. 创建对象和镜面
        triangle = Triangle(color=BLUE, fill_opacity=0.8).shift(LEFT * 2)
        mirror = Line(UP * 3, DOWN * 3, color=WHITE, stroke_width=4)
        
        # 2. 创建反射效果
        mirror_effect = MirrorReflection(
            triangle, 
            mirror=mirror,
            reflect_opacity=0.4,      # 调整反射透明度
            reflect_stroke_opacity=0.6
        )
        reflection = mirror_effect.get_reflection()
        
        # 3. 添加到场景
        self.add(mirror, triangle, reflection)
        self.wait()
        
        # 4. 演示动画 - 反射会实时更新！
        self.play(triangle.animate.shift(UP))
        self.wait(0.5)
        
        self.play(triangle.animate.scale(1.5))
        self.wait(0.5)
        
        self.play(triangle.animate.shift(RIGHT * 3))
        self.wait(0.5)
        
        self.play(Rotate(triangle, angle=PI/2))
        self.wait(0.5)
        
        # 5. 复杂形状演示
        square = Square(color=RED, fill_opacity=0.8).shift(RIGHT * 2 + DOWN)
        square_reflection = MirrorReflection(square, mirror=mirror).get_reflection()
        self.play(FadeIn(square), FadeIn(square_reflection))
        self.wait()
        
        self.play(square.animate.rotate(PI/3).shift(UP))
        self.wait(2)
