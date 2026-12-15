# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *

class AutoDemo(Scene):
    def construct(self):
        sc = self
        def interpolate_mobject(self, alpha: float):
            """
            实现动画效果的核心方法

            Parameters:
                alpha - 是一个介于 0 和 1 之间的参数，表示动画的进度
            """
            # 计算时间进度，考虑涟漪速度
            time_alpha = alpha * self.ripple_speed

            # 为每个涟漪计算不同的相位偏移，创建连续的涟漪效果
            for i, (ripple, glow_group) in enumerate(zip(self.ripples, self.glow_layers)):
                # 确定当前涟漪的颜色
                if self.use_multiple_colors:
                    ripple_color = self.colors[i % len(self.colors)]
                else:
                    ripple_color = self.colors[0]

                # 计算每个涟漪的相位偏移
                phase_offset = i / self.num_ripples

                # 计算当前涟漪的时间进度
                ripple_time = (time_alpha + phase_offset) % 1

                # 计算当前半径，从最小半径到最大半径
                current_radius = interpolate(self.min_radius, self.max_radius, ripple_time)

                # 计算透明度，如果启用淡出效果
                if self.fade_out:
                    # 使用正弦函数创建自然的淡出效果
                    opacity = np.sin(ripple_time * PI) * 0.8
                else:
                    opacity = 0.8

                # 确保透明度不为负数
                opacity = max(0, opacity)

                # 添加脉冲效果
                pulse_effect = np.sin(ripple_time * self.pulse_frequency * 2 * PI) * 0.2
                opacity = max(0, opacity + pulse_effect)

                # 创建新的圆环并更新属性
                new_ripple = Circle(
                    radius=current_radius,
                    stroke_color=ripple_color,
                    stroke_width=2,
                    stroke_opacity=opacity,
                    fill_opacity=0,
                ).move_to(self.mobject.get_center())

                # 更新涟漪对象
                ripple.become(new_ripple)

                # 更新发光层
                for j, glow in enumerate(glow_group):
                    phase = j / self.glow_num

                    # 设置发光层属性
                    glow.become(new_ripple.copy())
                    glow.set_stroke(
                        width=self.glow_width * (1 - phase) + 1,  # 宽度递减
                        color=ripple_color,
                        opacity=opacity * 0.3 * (1 - phase),  # 透明度递减
                    )
        self.wait(1)
