# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
random = Dot()

class AutoDemo(Scene):
    def construct(self):
        sc = self
        def interpolate_mobject(self, alpha):
            """插值函数，控制彩色气泡的动画效果"""
            dt = 1 / config.frame_rate  # 每帧的时间间隔
            for bubble in self.bubbles:
                # 上升
                bubble.shift(UP * bubble.rise_speed * dt)

                # 变大
                bubble.scale(1 + bubble.growth_rate * dt)

                # 透明度变化
                current_opacity = bubble.get_fill_opacity()
                new_opacity = current_opacity - bubble.fade_rate * dt

                # 如果气泡超出屏幕顶部或透明度降到0以下，则重置
                if new_opacity <= 0 or bubble.get_y() > config.frame_height / 2:
                    # 重置气泡
                    x_pos = random.uniform(
                        -config.frame_width / 2 + 1, config.frame_width / 2 - 1
                    )
                    y_pos = random.uniform(
                        -config.frame_height / 2, -config.frame_height / 2 + 2
                    )
                    bubble.move_to([x_pos, y_pos, 0])
                    bubble.set_fill(opacity=0.4)
                    bubble.set_stroke(opacity=0.4)
                else:
                    bubble.set_fill(opacity=new_opacity)
                    bubble.set_stroke(opacity=new_opacity)
        self.wait(1)
