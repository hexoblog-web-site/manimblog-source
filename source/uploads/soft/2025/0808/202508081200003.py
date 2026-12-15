# -*- coding: utf-8 -*-
# 四种布尔运算总览
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> BooleanOverview

from manim import *


class BooleanOverview(Scene):
    def construct(self):
        title = Text("图形布尔运算：四种结果", font_size=32).to_edge(UP)
        self.play(Write(title))

        # 左侧：两个原始椭圆（蓝、红），重叠部分可见
        e1 = Ellipse(width=3.2, height=4.2, fill_opacity=0.5,
                     color=BLUE, stroke_width=6).shift(LEFT * 2.2)
        e2 = e1.copy().set_color(RED).shift(RIGHT * 2.2)
        orig = VGroup(e1, e2).scale(0.75).shift(LEFT * 3.4 + DOWN * 0.3)
        orig_label = Text("原始两个图形", font_size=22).next_to(orig, DOWN)
        self.play(FadeIn(orig), FadeIn(orig_label))
        self.wait(0.4)

        items = [
            ("交集 Intersection", Intersection(e1, e2, color=GREEN,
                                              fill_opacity=0.7), TEAL),
            ("并集 Union", Union(e1, e2, color=ORANGE,
                                fill_opacity=0.5), ORANGE),
            ("差集 Difference", Difference(e1, e2, color=YELLOW,
                                          fill_opacity=0.7), YELLOW),
            ("对称差 Exclusion", Exclusion(e1, e2, color=PINK,
                                          fill_opacity=0.6), PINK),
        ]
        results = VGroup()
        for name, mobj, col in items:
            mobj.scale(0.28)
            lab = Text(name, font_size=20, color=col)
            cell = VGroup(mobj, lab).arrange(DOWN, buff=0.2)
            results.add(cell)
        results.arrange_in_grid(rows=2, cols=2, buff=(0.5, 0.9))
        results.scale(0.8).shift(RIGHT * 3.5)

        for cell in results:
            self.play(FadeIn(cell, shift=UP * 0.2), run_time=0.6)
        self.wait(1.2)
