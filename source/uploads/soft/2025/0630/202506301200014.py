# -*- coding: utf-8 -*-
"""155-4 三个配置入口：命令行 / 模块级 config / 场景内 camera。"""
from manim import *


class SceneConfig(Scene):
    def setup(self):
        print("[setup] 设置场景背景色")
        self.camera.background_color = "#12203A"
        super().setup()

    def construct(self):
        title = Text("场景配置的三层入口", font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.38)

        rows = [
            ("命令行", "-r 1080,1920   --fps 30",
             "像素画幅与帧率，优先级最高", TEAL_C),
            ("模块级 config", "config.frame_width = 8",
             "要在 Scene 实例化之前改", BLUE_B),
            ("场景内 camera", "self.camera.background_color = ...",
             "setup() 里改，下一帧就生效", ORANGE),
        ]

        for i, (head, code, desc, color) in enumerate(rows):
            y = 1.65 - i * 1.75
            h = Text(head, font_size=19, color=color)
            h.move_to([-4.55, y + 0.32, 0], aligned_edge=LEFT)
            c = Text(code, font="Consolas", font_size=20, color=WHITE)
            c.move_to([-4.55, y - 0.15, 0], aligned_edge=LEFT)
            d = Text(desc, font_size=18, color=GREY_A)
            d.move_to([2.05, y, 0], aligned_edge=LEFT)
            self.play(FadeIn(h), FadeIn(c), FadeIn(d), run_time=0.8)

        cap = Text("本视频背景 #12203A，就是 setup() 里设的",
                   font_size=20, color=YELLOW)
        cap.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(cap, shift=UP * 0.12), run_time=0.6)
        self.wait(1.4)
