# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AutoDemo

from manim import *
bubble_count = 25,  # 气泡数量
bubble_size_range = (0.1, 0.5),  # 气泡大小范围
colors = None,  # 气泡颜色列表
fade_rate_range = (0.02, 0.06),  # 消失速度范围
growth_rate_range = (0.005, 0.015),  # 生长速度范围
rise_speed_range = (0.6, 2.2),  # 上升速度范围
kwargs = Dot()

class AutoDemo(Scene):
    def construct(self):
        sc = self
        # 创建气泡组
        self.bubbles = VGroup()
        self.bubble_count = bubble_count
        self.bubble_size_range = bubble_size_range
        self.rise_speed_range = rise_speed_range
        self.growth_rate_range = growth_rate_range
        self.fade_rate_range = fade_rate_range
        self.colors = colors or [RED, BLUE, GREEN, YELLOW, PURPLE, ORANGE]

        # 保存运行时间，从kwargs中获取或使用默认值
        self.run_time = kwargs.get("run_time", 5.0)

        # 初始化气泡
        for _ in range(bubble_count):
            bubble = self.create_bubble()
            self.bubbles.add(bubble)

        # 调用父类初始化
        super().__init__(self.bubbles, **kwargs)
        __auto_mobj = (super().__init__(self.bubbles, **kwargs))
        if isinstance(__auto_mobj, Mobject):
            self.add(__auto_mobj)
        self.wait(1)
