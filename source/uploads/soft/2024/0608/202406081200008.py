# -*- coding: utf-8 -*-
# 065 支1：--save_sections 到底产出什么（主视频 + sections/ + index JSON）
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> SectionOutput

from manim import *


class SectionOutput(Scene):
    """--save_sections 不会替代主视频：主视频照常合并，分段视频是额外的，
    再附一个 JSON 索引。文件名格式 {stem}_{序号四位}_{slug}.mp4。"""

    def construct(self):
        title = Text("--save_sections 的产物", font="STLiti", font_size=34)
        title.to_edge(UP, buff=0.45)
        self.play(Write(title), run_time=0.8)

        # 主视频
        main_box = RoundedRectangle(corner_radius=0.12, width=5.2, height=0.72,
                                    stroke_color=BLUE, stroke_width=2)
        main_box.set_fill(BLUE, 0.1)
        main_txt = Text("SecTest.mp4", font="Consolas", font_size=22, color=BLUE)
        main_txt.move_to(main_box)
        main = VGroup(main_box, main_txt).shift(UP * 1.75 + LEFT * 1.2)

        main_tag = Text("主视频（照常生成）", font="STLiti", font_size=22, color=GREY_B)
        main_tag.next_to(main, RIGHT, buff=0.3)

        self.play(FadeIn(main, shift=RIGHT * 0.2), FadeIn(main_tag), run_time=0.8)

        # sections 目录
        dir_txt = Text("sections/", font="Consolas", font_size=24, color=GREY_A)
        dir_txt.next_to(main, DOWN, buff=0.55).align_to(main, LEFT)

        files = [
            ("SecTest_0000_part1.mp4", BLUE),
            ("SecTest_0001_part2-mid.mp4", GREEN),
            ("SecTest.json", ORANGE),
        ]
        rows = VGroup()
        for name, col in files:
            t = Text(name, font="Consolas", font_size=19, color=col)
            rows.add(t)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        rows.next_to(dir_txt, DOWN, buff=0.22).align_to(dir_txt, LEFT).shift(RIGHT * 0.5)

        self.play(FadeIn(dir_txt, shift=DOWN * 0.15), run_time=0.5)
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.15), run_time=0.45)

        # 命名规则
        fmt_box = RoundedRectangle(corner_radius=0.12, width=6.4, height=1.15,
                                   stroke_color=GREY_B, stroke_width=2)
        fmt_box.set_fill(BLACK, 0)
        fmt_txt = Text("{stem}_{0000}_{slug}.mp4", font="Consolas",
                       font_size=22, color=YELLOW)
        fmt_note = Text("序号从 0 起，slug 由段名生成", font="STLiti",
                        font_size=20, color=GREY_B)
        fmt = VGroup(fmt_box, fmt_txt, fmt_note)
        fmt_txt.move_to(fmt_box).shift(UP * 0.22)
        fmt_note.move_to(fmt_box).shift(DOWN * 0.28)
        fmt.to_corner(DR, buff=0.55)

        self.play(FadeIn(fmt, shift=UP * 0.2), run_time=0.8)
        self.wait(1.0)

        # slug 规则替换说明
        slug_txt = Text("空格 / 标点 → -  ，中文原样保留", font="STLiti",
                        font_size=22, color=GREEN)
        slug_txt.next_to(dir_txt, UP, buff=0.3).align_to(dir_txt, LEFT)
        self.play(FadeIn(slug_txt), run_time=0.6)
        self.wait(2.6)