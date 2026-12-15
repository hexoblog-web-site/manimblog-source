# -*- coding: utf-8 -*-
"""155-1 生命周期实证：setup / construct / tear_down 里的动画都会渲染。"""
from manim import *


class LifecycleOrder(Scene):
    def setup(self):
        print("[setup] 1/4 准备阶段")
        self.title = Text("Scene 的一生", font_size=32, color=WHITE)
        self.title.to_edge(UP, buff=0.38)
        self.play(FadeIn(self.title), run_time=0.6)
        self.card("setup()", "准备：数据和属性", BLUE, 0)

    def card(self, name, desc, color, index):
        box = RoundedRectangle(corner_radius=0.12, width=2.75, height=1.35,
                               stroke_color=color, stroke_width=2.5,
                               fill_color=color, fill_opacity=0.12)
        t = Text(name, font_size=20, color=color)
        d = Text(desc, font_size=15, color=GREY_A)
        inner = VGroup(t, d).arrange(DOWN, buff=0.14).move_to(box.get_center())
        g = VGroup(box, inner).move_to([-4.15 + index * 2.77, 0.15, 0])
        self.play(FadeIn(g, shift=UP * 0.18), run_time=0.6)
        return g

    def construct(self):
        print("[construct] 2/4 主流程")
        self.card("construct()", "写动画：play / wait", GREEN_B, 1)

        cap = Text("顺序写在 Manager.render() 里：setup → construct → "
                   "tear_down → post_construct", font_size=20, color=GREY_A)
        cap.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(cap, shift=UP * 0.12), run_time=0.6)
        self.wait(0.8)

    def tear_down(self):
        print("[tear_down] 3/4 清理阶段")
        self.card("tear_down()", "清理：释放和统计", ORANGE, 2)
        print("[tear_down] 这张卡是 tear_down 里播出来的")

        # post_construct 不是场景钩子，只能借 tear_down 的窗口把它画出来
        box = RoundedRectangle(corner_radius=0.12, width=2.75, height=1.35,
                               stroke_color=GREY_D, stroke_width=2,
                               fill_opacity=0)
        t = Text("post_construct()", font_size=17, color=GREY_B)
        d = Text("收尾：视频封口", font_size=15, color=GREY_B)
        inner = VGroup(t, d).arrange(DOWN, buff=0.14).move_to(box.get_center())
        last = VGroup(box, inner).move_to([4.16, 0.15, 0])
        self.play(FadeIn(last), run_time=0.6)
