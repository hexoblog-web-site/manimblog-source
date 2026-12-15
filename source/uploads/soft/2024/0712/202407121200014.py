# -*- coding: utf-8 -*-
"""073 支3: 项目 manim.cfg 实例 —— 用真实可用键统一项目配置。"""
from manim import *


class ProjectCfg(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("项目根目录放一份 manim.cfg", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        lines = [
            ("[CLI]", YELLOW),
            ("frame_rate = 60", WHITE),
            ("pixel_width = 1920", WHITE),
            ("pixel_height = 1080", WHITE),
            ("background_color = #0B1E3A", WHITE),
            ("format = mp4", WHITE),
        ]
        cfg = VGroup(*[Text(s, font_size=27, color=c, font="Consolas") for s, c in lines])
        cfg.arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        box = SurroundingRectangle(cfg, color=YELLOW, buff=0.35, stroke_width=2)
        group = VGroup(box, cfg).shift(LEFT * 2.2 + DOWN * 0.15)
        self.play(Create(box), LaggedStart(*[FadeIn(x) for x in cfg], lag_ratio=0.15, run_time=1.4))
        self.wait(0.3)

        # 右侧：以后渲染只需 manim -qh scene.py
        cmd = VGroup(
            Text("以后每次渲染：", font_size=22, color=GREY_B, **kw),
            Text("manim -qh scene.py MyScene", font_size=22, color=GREEN, font="Consolas"),
            Text("不必再敲 --fps 60 --resolution", font_size=20, color=GREY_B, **kw),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        cmd.shift(RIGHT * 3.0 + DOWN * 0.15)
        self.play(FadeIn(cmd), run_time=0.7)
        self.wait(0.4)

        note = Text("项目 cfg 只影响同目录及其子目录的场景", font_size=21, color=GREY_B, **kw).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.0)
