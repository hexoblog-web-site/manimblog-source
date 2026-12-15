# -*- coding: utf-8 -*-
"""044 场景4：next_section 分段输出、--save_sections 与常用标志。"""
from manim import *

CN = "STLiti"
MONO = "Consolas"


class SectionsAndFlags(Scene):
    """next_section + --save_sections 分段输出；-a/-p/--show_in_file_browser。"""

    def construct(self):
        title = VGroup(
            Text("分段输出与常用标志", font=CN, font_size=29, color=BLUE_B),
            Text("  --save_sections", font=MONO, font_size=16, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        # 左侧：片段时间线
        lh = Text("片段时间线", font=CN, font_size=18, color=TEAL).move_to(LEFT * 3.7 + UP * 2.25)
        bar = Rectangle(width=5.4, height=0.5, color=GREY_B, stroke_width=1.5)
        bar.move_to(LEFT * 3.7 + UP * 1.45)
        segA = Rectangle(width=2.4, height=0.5, fill_color=TEAL, fill_opacity=0.5,
                         stroke_color=TEAL, stroke_width=1.5).move_to(LEFT * 4.6 + UP * 1.45)
        segB = Rectangle(width=2.4, height=0.5, fill_color=BLUE, fill_opacity=0.5,
                         stroke_color=BLUE, stroke_width=1.5).move_to(LEFT * 2.2 + UP * 1.45)
        labA = Text("A", font=MONO, font_size=16, color=WHITE).move_to(segA.get_center())
        labB = Text("B", font=MONO, font_size=16, color=WHITE).move_to(segB.get_center())
        self.play(FadeIn(lh), FadeIn(bar), FadeIn(segA), FadeIn(segB),
                  FadeIn(labA), FadeIn(labB), run_time=0.8)

        code = VGroup(
            Text('self.next_section("A")', font=MONO, font_size=14, color=TEAL),
            Text('self.next_section("B")', font=MONO, font_size=14, color=BLUE),
            Text("manim --save_sections scene.py", font=MONO, font_size=14, color=YELLOW),
        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to(LEFT * 3.7 + DOWN * 0.15)
        self.play(FadeIn(code), run_time=0.6)

        out = VGroup(
            Text("sections/", font=MONO, font_size=13, color=GREY_A),
            Text("Scene_0000_A.mp4", font=MONO, font_size=13, color=TEAL),
            Text("Scene_0001_B.mp4", font=MONO, font_size=13, color=BLUE),
            Text("Scene.json", font=MONO, font_size=13, color=YELLOW),
        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(LEFT * 3.7 + DOWN * 1.95)
        self.play(FadeIn(out), run_time=0.5)

        # 右侧：常用标志表
        rh = Text("常用标志", font=CN, font_size=18, color=PURPLE).move_to(RIGHT * 3.8 + UP * 2.25)
        flags = [
            ("-a", "渲染文件里全部场景", TEAL),
            ("-p", "渲染后播放成片", BLUE),
            ("-l", "实时预览（0.22.1 新义）", PURPLE),
            ("--show_in_file_browser", "在文件浏览器中打开", ORANGE),
            ("-f / -i", "0.22.1 已移除", RED),
        ]
        frows = VGroup()
        for fl, desc, col in flags:
            r = VGroup(
                Text(fl, font=MONO, font_size=14, color=col),
                Text(desc, font=CN, font_size=14, color=GREY_A),
            ).arrange(RIGHT, buff=0.22)
            frows.add(r)
        frows.arrange(DOWN, buff=0.26, aligned_edge=LEFT).move_to(RIGHT * 3.7 + DOWN * 0.3)
        self.play(FadeIn(rh), FadeIn(frows), run_time=0.8)

        note = VGroup(
            Text("每个片段至少要有一个动画，空片段会被自动移除，不会报错。",
                 font=CN, font_size=14, color=YELLOW),
        ).move_to(DOWN * 3.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.2)
