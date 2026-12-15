# -*- coding: utf-8 -*-
"""034 场景4：不用内置类——LaggedStart + FadeIn(shift) 自定义逐字节奏，Circumscribe 强调。"""
from manim import *

CN = "STLiti"      # 中文说明专用中文字体
MONO = "Consolas"  # 纯英文/代码等宽字体


class LaggedCustom(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        title = VGroup(
            Text("自定义逐字：LaggedStart + FadeIn(shift)", font=CN,
                 font_size=30, color=YELLOW, warn_missing_font=False),
            Text("lag_ratio", font=MONO, font_size=18, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)

        # ① lag_ratio=0.25：每个字淡入并轻微上移，错峰出现
        cap1 = VGroup(
            Text("① lag_ratio=0.25：", font=CN, font_size=18, color=TEAL, warn_missing_font=False),
            Text("FadeIn(shift=UP*0.35)", font=MONO, font_size=17, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.15).to_edge(LEFT, buff=0.8).shift(UP * 1.55)
        chars = [Text(c, font=CN, font_size=44, color=c_col, warn_missing_font=False)
                 for c, c_col in zip("逐字出现有讲究",
                                     [BLUE, TEAL, GREEN, YELLOW, ORANGE, RED, PURPLE])]
        char_group = VGroup(*chars).arrange(RIGHT, buff=0.18)
        char_group.next_to(cap1, DOWN, buff=0.35).to_edge(LEFT, buff=0.8)
        self.play(FadeIn(cap1), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.35) for c in chars],
                              lag_ratio=0.25), run_time=2.0)

        # ② lag_ratio=0：对照，全部同时淡入
        cap2 = VGroup(
            Text("② lag_ratio=0：", font=CN, font_size=18, color=ORANGE, warn_missing_font=False),
            Text("同时出现（对照）", font=CN, font_size=18, color=GREY_B, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.15).next_to(char_group, DOWN, buff=0.6).to_edge(LEFT, buff=0.8)
        chars2 = [Text(c, font=CN, font_size=34, color=GREY_B, warn_missing_font=False)
                  for c in "同时出现"]
        group2 = VGroup(*chars2).arrange(RIGHT, buff=0.2)
        group2.next_to(cap2, DOWN, buff=0.2).to_edge(LEFT, buff=0.8)
        self.play(FadeIn(cap2), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(c) for c in chars2], lag_ratio=0), run_time=0.6)

        # ③ Circumscribe 圈选强调最后三个字
        self.play(Circumscribe(VGroup(*chars[-3:]), color=YELLOW,
                               time_width=0.4, run_time=0.9))

        note = VGroup(
            Text("结论：", font=CN, font_size=17, color=GREEN, warn_missing_font=False),
            Text("LaggedStart", font=MONO, font_size=17, color=YELLOW, warn_missing_font=False),
            Text(" 不依赖内置类，自己拆字自己排节奏，最灵活", font=CN,
                 font_size=17, color=WHITE, warn_missing_font=False),
        ).arrange(RIGHT, buff=0.1).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.0)
