# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AngleDotParams

from manim import *
class AngleDotParams(Scene):
    """3.3 dot=True 会在角弧旁放一个小点，用来区分画面里的多个角。
    dot_radius 调点的大小，dot_distance 调点到弧的距离，dot_color 调颜色。
    """
    def construct(self):
        title = Text("角度中的点 dot", font="STLiti", font_size=34).to_edge(UP)
        self.play(Write(title), run_time=0.8)
        specs = [
            (dict(dot=True, dot_radius=0.02, dot_color=RED), "小红点 0.02"),
            (dict(dot=True, dot_radius=0.08, dot_color=BLUE), "大蓝点 0.08"),
            (dict(dot=True, dot_distance=0.2, dot_color=GREEN), "近距离 0.2"),
            (dict(dot=True, dot_distance=0.8, dot_color=YELLOW), "远距离 0.8"),
        ]
        groups = VGroup()
        for kw, name in specs:
            l1 = Line(LEFT, RIGHT, color=GREY_B)
            l2 = Line(DOWN, UP, color=GREY_B)
            arc = Angle(l1, l2, radius=0.45, color=WHITE, **kw)
            cap = Text(name, font="STLiti", font_size=22)
            cap.next_to(VGroup(l1, l2), DOWN, buff=0.35)
            groups.add(VGroup(l1, l2, arc, cap))
        groups.arrange(RIGHT, buff=1.1).scale(0.85)
        self.play(LaggedStart(*[FadeIn(g) for g in groups], lag_ratio=0.3),
                  run_time=2.4)
        self.wait(3.0)
