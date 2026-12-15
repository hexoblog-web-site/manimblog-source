# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> Example03

from manim import *
from manim import *
from manim.scene.scene import Scene
class WaveText(Animation):
    """波浪形文字特效动画类"""
    def __init__(
        self, text_mobject, amplitude=0.2, frequency=2, phase=0, direction=UP, **kwargs
    ):
        # 保存参数
        self.amplitude = amplitude
        self.frequency = frequency
        self.phase = phase
        self.direction = direction
        # 获取文本对象中的所有子对象（每个字符）
        self.chars = text_mobject.submobjects
        # 记录每个字符的原始位置
        self.original_positions = [char.get_center() for char in self.chars]
        super().__init__(text_mobject, **kwargs)
class Example03(Scene):
    """数学公式文字特效简单示例场景"""
    def construct(self):
        # 创建数学公式文本
        text = MathTex("E", "=", "m", "c", "^2", font_size=60)
        # 显示公式并应用波浪动画
        self.play(Write(text))
        self.wait()
        # 应用垂直波浪效果
        wave_animation = WaveText(
            text, amplitude=0.2, frequency=2, run_time=2, rate_func=linear
        )
        self.play(wave_animation)
        self.wait()
        # 应用水平波浪效果
        wave_animation2 = WaveText(
            text, amplitude=0.4, frequency=1, direction=RIGHT, run_time=2, rate_func=linear
        )
        self.play(wave_animation2)
        self.wait()
