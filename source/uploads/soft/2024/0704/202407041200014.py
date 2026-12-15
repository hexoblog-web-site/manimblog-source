# -*- coding: utf-8 -*-
"""071 支3: 异常安全 —— try/finally 保证块内抛异常也回滚。"""
from manim import *


class ExceptionRollback(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("异常安全：抛异常也能还原", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        # 三段流程：进入 -> 抛异常 -> finally 回滚
        flow = VGroup(
            VGroup(Text("进入前", font_size=24, color=WHITE, **kw),
                   Text("frame_rate = 60", font_size=22, color=GREY_B, font="Consolas")),
            VGroup(Text("块内抛异常", font_size=24, color=RED, **kw),
                   Text("frame_rate = 12", font_size=22, color=RED, font="Consolas")),
            VGroup(Text("finally 回滚", font_size=24, color=GREEN, **kw),
                   Text("frame_rate = 60", font_size=22, color=GREEN, font="Consolas")),
        )
        for item in flow:
            item.arrange(DOWN, buff=0.22)
            item.add(SurroundingRectangle(item, color=WHITE, buff=0.25, stroke_width=2))
        flow.arrange(RIGHT, buff=0.6).shift(DOWN * 0.25)
        for item in flow:
            self.play(FadeIn(item), run_time=0.6)
        self.wait(0.4)

        arrows = VGroup(
            Arrow(flow[0].get_right() + RIGHT * 0.02, flow[1].get_left() + LEFT * 0.02,
                  color=YELLOW, stroke_width=3, buff=0),
            Arrow(flow[1].get_right() + RIGHT * 0.02, flow[2].get_left() + LEFT * 0.02,
                  color=YELLOW, stroke_width=3, buff=0),
        )
        self.play(GrowArrow(arrows[0]), GrowArrow(arrows[1]), run_time=0.5)
        self.wait(0.4)

        code = Text("try: yield  /  finally: config.update(original)",
                    font_size=21, color=YELLOW, font="Consolas").to_edge(DOWN, buff=0.35)
        self.play(FadeIn(code), run_time=0.5)
        self.wait(2.0)
