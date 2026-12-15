# -*- coding: utf-8 -*-
"""073 支0: 配置优先级链 —— 三层 cfg + 命令行，后者覆盖前者。"""
from manim import *


class ConfigPriority(Scene):
    def construct(self):
        kw = dict(font="STLiti")
        title = Text("配置的优先级：谁覆盖谁", font_size=36, color=RED, **kw).to_edge(UP, buff=0.35)
        rule = Line(LEFT * 6.6, RIGHT * 6.6, color=BLUE_B, stroke_width=3).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(title), FadeIn(rule), run_time=0.7)

        # 从低到高的四层，越往上优先级越高
        layers = [
            ("库默认 default.cfg", GREY_B, "最低"),
            ("用户 ~/manim.cfg", GREEN, ""),
            ("项目 ./manim.cfg", TEAL, ""),
            ("命令行 -qh --fps 60", BLUE, "最高"),
        ]
        rows = VGroup()
        for text, color, tag in layers:
            bar = Rectangle(width=7.2, height=0.72, fill_color=color, fill_opacity=0.3,
                            stroke_color=color, stroke_width=2)
            label = Text(text, font_size=24, color=WHITE, **kw).move_to(bar.get_center())
            item = VGroup(bar, label)
            if tag:
                item.add(Text(tag, font_size=18, color=YELLOW, **kw)
                         .next_to(bar, RIGHT, buff=0.25))
            rows.add(item)
        rows.arrange(UP, buff=0.18).move_to(DOWN * 0.25)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in rows],
                              lag_ratio=0.22, run_time=1.6))
        self.wait(0.3)

        arrow = Arrow(rows[0].get_bottom() + DOWN * 0.1,
                      rows[-1].get_top() + UP * 0.1, color=YELLOW, stroke_width=4, buff=0)
        arrow.next_to(rows, LEFT, buff=0.45)
        hint = Text("优先级\n由低到高", font_size=18, color=YELLOW, **kw).next_to(arrow, LEFT, buff=0.15)
        self.play(GrowArrow(arrow), FadeIn(hint), run_time=0.7)
        self.wait(1.0)

        note = Text("源码 config_file_paths() 只列 3 个 cfg 文件，命令行再盖一层",
                    font_size=21, color=GREY_B, **kw).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.2)
