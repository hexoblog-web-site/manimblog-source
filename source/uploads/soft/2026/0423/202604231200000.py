# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> Example01

from manim import *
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
class Example01(Scene):
    """波浪文字特效完整示例场景"""
    def construct(self):
        # 创建多个文本对象，展示不同参数的效果
        text1 = Text("Hello Manim!", font_size=40).shift(UP * 2)
        text2 = Text("Large Amplitude", font_size=40).shift(UP * 0.5)
        text3 = Text("High Frequency", font_size=40).shift(DOWN * 0.5)
        text4 = Text("Horizontal Wave", font_size=40).shift(DOWN * 2)
        # 为每个文本创建不同参数的波浪动画
        wave_anim1 = WaveText(
            text1, amplitude=0.3, frequency=2, run_time=3, rate_func=linear
        )
        wave_anim2 = WaveText(
            text2, amplitude=0.5, frequency=1, run_time=3, rate_func=linear
        )
        wave_anim3 = WaveText(
            text3, amplitude=0.1, frequency=5, run_time=3, rate_func=linear
        )
        wave_anim4 = WaveText(
            text4, amplitude=0.3, frequency=3, direction=RIGHT, run_time=3, rate_func=linear
        )
        # 显示所有文本并同时播放动画
        self.play(FadeIn(text1), FadeIn(text2), FadeIn(text3), FadeIn(text4))
        self.play(wave_anim1, wave_anim2, wave_anim3, wave_anim4)
        self.wait()
        self.wait(2.60)
