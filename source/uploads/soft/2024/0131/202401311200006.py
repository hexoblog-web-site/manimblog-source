# -*- coding: utf-8 -*-
"""035 场景1：font 差异——STLiti 中文正常 vs Consolas 中文走回退/方块。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class FontCompareScene(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"
        title = VGroup(
            Text("字体差异", font=CN, font_size=36, color=YELLOW),
            Text("font = STLiti / Consolas", font=MONO, font_size=20, color=WHITE),
        ).arrange(RIGHT, buff=0.5).to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.6)

        # 左：中文用 STLiti（正确）
        box_l = RoundedRectangle(corner_radius=0.2, height=2.7, width=5.5,
                                 stroke_color=TEAL, stroke_width=2,
                                 fill_color="#0f2a2a", fill_opacity=0.5)
        box_l.to_edge(LEFT, buff=0.6).shift(DOWN * 0.35)
        tag_l = VGroup(
            Text("中文", font=CN, font_size=18, color=TEAL),
            Text('font="STLiti"', font=MONO, font_size=16, color=WHITE),
        ).arrange(RIGHT, buff=0.2).move_to(box_l.get_top() + DOWN * 0.4)
        zh_l = Text("中文文本排版", font=CN, font_size=40, color=YELLOW)
        zh_l.move_to(box_l.get_center() + DOWN * 0.25)
        ok = Text("6 字形 · 清晰", font=CN, font_size=16, color=GREEN)
        ok.move_to(box_l.get_bottom() + UP * 0.35)
        self.play(FadeIn(box_l), FadeIn(tag_l), run_time=0.5)
        self.play(FadeIn(zh_l), run_time=0.6)
        self.play(FadeIn(ok), run_time=0.4)

        # 右：中文用 Consolas（错误，回退/方块）
        box_r = RoundedRectangle(corner_radius=0.2, height=2.7, width=5.5,
                                 stroke_color=RED, stroke_width=2,
                                 fill_color="#2a1214", fill_opacity=0.5)
        box_r.to_edge(RIGHT, buff=0.6).shift(DOWN * 0.35)
        tag_r = VGroup(
            Text("中文", font=CN, font_size=18, color=RED),
            Text('font="Consolas"', font=MONO, font_size=16, color=WHITE),
        ).arrange(RIGHT, buff=0.2).move_to(box_r.get_top() + DOWN * 0.4)
        zh_r = Text("中文文本排版", font=MONO, font_size=40, color=RED)
        zh_r.move_to(box_r.get_center() + DOWN * 0.25)
        bad = VGroup(
            Text("30 字形 · 回退方块", font=CN, font_size=16, color=RED),
        ).move_to(box_r.get_bottom() + UP * 0.35)
        self.play(FadeIn(box_r), FadeIn(tag_r), run_time=0.5)
        self.play(FadeIn(zh_r), run_time=0.6)
        self.play(FadeIn(bad), run_time=0.4)

        note = Text("中文若用纯英文字体，Pango 找不到字形就走系统回退，可能显示成方块",
                    font=CN, font_size=17, color=GREY_B).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(1.4)
