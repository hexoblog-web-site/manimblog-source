# -*- coding: utf-8 -*-
# 065 支4：空段会被丢弃，索引 JSON 里有什么
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> EmptySection

from manim import *


class EmptySection(Scene):
    """文件写入器在每次 next_section 前会回收上一个空段（finish_last_section），
    所以结尾多写一个 next_section 不会产生空文件。索引 JSON 带每段的名字、
    类型、文件名和 ffmpeg 读出的时长/帧数等元信息。"""

    def construct(self):
        title = Text("空段被回收，索引带元信息", font="STLiti", font_size=32)
        title.to_edge(UP, buff=0.45)
        self.play(Write(title), run_time=0.8)

        # 三个 section，最后一个是空的
        def chip(name, color, empty=False):
            box = RoundedRectangle(corner_radius=0.1, width=2.5, height=0.62,
                                   stroke_color=color, stroke_width=2)
            box.set_fill(color, 0.1 if not empty else 0)
            t = Text(name, font="Consolas", font_size=17, color=color)
            t.move_to(box)
            g = VGroup(box, t)
            if empty:
                ln = Line(box.get_corner(UL) + RIGHT * 0.2 + DOWN * 0.12,
                          box.get_corner(DR) + LEFT * 0.2 + UP * 0.12,
                          color=GREY_B, stroke_width=2)
                g.add(ln)
            return g

        c1 = chip("part1", BLUE)
        c2 = chip("part2", GREEN)
        c3 = chip("empty_tail", GREY_B, empty=True)
        chain = VGroup(c1, c2, c3).arrange(RIGHT, buff=0.55).shift(UP * 1.45)
        self.play(FadeIn(chain, shift=UP * 0.15), run_time=0.8)

        pop = Text("is_empty() → pop()", font="Consolas", font_size=18, color=RED)
        pop.next_to(c3, DOWN, buff=0.2)
        self.play(FadeIn(pop), c3[0].animate.set_stroke(GREY_D), run_time=0.7)

        keep = Text("只留下有动画的段", font="STLiti", font_size=21, color=GREEN)
        keep.next_to(pop, DOWN, buff=0.2)
        self.play(FadeIn(keep), run_time=0.6)
        self.wait(0.9)

        # JSON 字段表
        hdr = Text("SecTest.json", font="Consolas", font_size=20, color=ORANGE)
        hdr.next_to(keep, DOWN, buff=0.55).align_to(c1, LEFT)

        fields = [
            ("name", "段名（原样，不分词）"),
            ("type", "default.normal"),
            ("video", "分段文件名"),
            ("duration", "ffmpeg 读出的真实时长"),
        ]
        keys = VGroup()
        vals = VGroup()
        for k, v in fields:
            keys.add(Text(k, font="Consolas", font_size=17, color=BLUE_B))
            vals.add(Text(v, font="STLiti", font_size=17, color=GREY_A))
        keys.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        vals.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        vals.next_to(keys, RIGHT, buff=0.5)
        for v in vals:
            v.align_to(vals[0], LEFT)
        rows = VGroup(*[VGroup(keys[i], vals[i]) for i in range(len(fields))])
        rows.next_to(hdr, DOWN, buff=0.22).align_to(hdr, LEFT).shift(RIGHT * 0.25)

        self.play(FadeIn(hdr), run_time=0.5)
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.12), run_time=0.4)

        more = Text("width / height / nb_frames / avg_frame_rate / codec_name",
                    font="Consolas", font_size=15, color=GREY_B)
        more.next_to(rows, DOWN, buff=0.28).align_to(rows, LEFT)
        self.play(FadeIn(more), run_time=0.6)
        self.wait(2.4)
