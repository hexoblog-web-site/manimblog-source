# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> CircleSizeColor

from manim import *
class CircleSizeColor(Scene):
    """3.1 Circle 用 radius、Annulus 用 inner/outer_radius、Ellipse 用 width/height 调大小。
    三种形状都靠 color 指定颜色，下面按 3 行 3 列把 9 个示例排开便于对照。
    """
    def construct(self):
        title = Text("大小和颜色", font="STLiti", font_size=34).to_edge(UP)
        self.play(Write(title), run_time=0.8)
        circles = [Circle(radius=r, color=c) for r, c in
                   ((0.15, RED), (0.35, BLUE), (0.60, YELLOW))]
        annuli = [Annulus(inner_radius=i, outer_radius=o, color=c)
                  for i, o, c in ((0.10, 0.22, RED), (0.20, 0.40, BLUE),
                                 (0.35, 0.65, YELLOW))]
        ellipses = [Ellipse(width=w, height=h, color=c)
                    for w, h, c in ((0.5, 0.25, RED), (1.0, 0.5, BLUE),
                                   (1.6, 0.8, YELLOW))]
        cells = VGroup()
        for row in (circles, annuli, ellipses):
            cells.add(*row)
        cells.arrange_in_grid(rows=3, cols=3, buff=(1.2, 0.9))
        labels = VGroup(*[Text(n, font="STLiti", font_size=22)
                          for n in ("Circle", "Annulus", "Ellipse")])
        for lab, row in zip(labels, (circles, annuli, ellipses)):
            lab.next_to(VGroup(*row), LEFT, buff=0.6)
        VGroup(cells, labels).scale(0.9).shift(DOWN * 0.3)
        self.play(LaggedStart(*[FadeIn(x) for x in cells], lag_ratio=0.12),
                  run_time=2.4)
        self.play(FadeIn(labels), run_time=0.6)
        self.wait(2.6)
