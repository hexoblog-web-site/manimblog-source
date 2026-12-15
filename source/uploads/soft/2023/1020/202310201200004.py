# -*- coding: utf-8 -*-
"""011-S0：新建项目的目录结构（main.py / manim.cfg / media 的关系）。Manim CE 0.22.1 实跑脚本。"""
from manim import *

CN = "STLiti"      # 中文一律 STLiti
MONO = "Consolas"  # 英文 / 代码一律 Consolas


class ProjectStructure(Scene):
    """用依赖图讲清新项目三件套：场景源码、CLI 配置、渲染产物。"""

    def construct(self):
        title = VGroup(
            Text("新建项目的目录结构", font=CN, font_size=29, color=BLUE_B),
            Text("  manim init project my_proj", font=MONO, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.42).to_edge(UP, buff=0.45)
        intro = Text("一条命令生成两个文件，渲染后再长出 media 目录",
                     font=CN, font_size=17, color=WHITE).next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.6)
        self.play(FadeIn(intro), run_time=0.5)

        def card(lab, sub, col):
            box = RoundedRectangle(
                corner_radius=0.16, height=1.3, width=3.5,
                color=col, fill_color=col, fill_opacity=0.2, stroke_width=2,
            )
            body = VGroup(
                Text(lab, font=MONO, font_size=21, color=col),
                Text(sub, font=CN, font_size=14, color=GRAY_B),
            ).arrange(DOWN, buff=0.14).move_to(box.get_center())
            return VGroup(box, body)

        main = card("main.py", "场景源码", BLUE_B).move_to(LEFT * 3.6 + UP * 1.15)
        cfg = card("manim.cfg", "[CLI] 配置覆盖", YELLOW_B).move_to(RIGHT * 3.6 + UP * 1.15)
        media = card("media/", "渲染产物", TEAL_B).shift(DOWN * 0.75)
        for g in (main, cfg, media):
            self.play(FadeIn(g, shift=UP * 0.12), run_time=0.55)

        a1 = Arrow(main.get_bottom(), media.get_left() + UP * 0.35,
                   buff=0.12, color=BLUE_B, stroke_width=2.4)
        a2 = Arrow(cfg.get_bottom(), media.get_right() + UP * 0.35,
                   buff=0.12, color=YELLOW_B, stroke_width=2.4)
        self.play(Create(a1), Create(a2), run_time=0.8)

        note = VGroup(
            Text("实测默认 ", font=CN, font_size=15, color=GRAY_B),
            Text("config.media_dir='./media'", font=MONO, font_size=14, color=GRAY_B),
            Text("，成品在 videos/ 下", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.12).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note, shift=UP * 0.12), run_time=0.6)
        self.wait(1.5)
