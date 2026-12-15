# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> AngleQuadrant

from manim import *
class AngleQuadrant(Scene):
    """3.2 quadrant 决定角标记落在哪个象限，other_angle 决定旋转方向。
    8 种组合按 2 行 4 列排开，方便逐一对照；每条弧都基于同一组相交直线。
    """
    def construct(self):
        title = Text("角度位置 quadrant / other_angle", font="STLiti", font_size=30).to_edge(UP)
        self.play(Write(title), run_time=0.8)
        combos = [
            (dict(), "默认 (1,1)"),
            (dict(quadrant=(1, -1)), "(1,-1)"),
            (dict(quadrant=(-1, 1)), "(-1,1)"),
            (dict(quadrant=(-1, -1)), "(-1,-1)"),
            (dict(other_angle=True), "other 默认"),
            (dict(quadrant=(1, -1), other_angle=True), "other (1,-1)"),
            (dict(quadrant=(-1, 1), other_angle=True), "other (-1,1)"),
            (dict(quadrant=(-1, -1), other_angle=True), "other (-1,-1)"),
        ]
        l1 = Line(LEFT + 1 / 3 * UP, RIGHT + 1 / 3 * DOWN, color=GREY_B)
        l2 = Line(DOWN + 1 / 3 * RIGHT, UP + 1 / 3 * LEFT, color=GREY_B)
        cells = VGroup()
        for kw, name in combos:
            c = VGroup(l1.copy(), l2.copy())
            arc = Angle(c[0], c[1], radius=0.35, color=YELLOW, **kw)
            cap = Text(name, font="STLiti", font_size=18).next_to(c, DOWN, buff=0.25)
            cells.add(VGroup(c, arc, cap))
        cells.arrange_in_grid(rows=2, cols=4, buff=(1.2, 0.9)).scale(0.8)
        self.play(LaggedStart(*[FadeIn(x) for x in cells], lag_ratio=0.15),
                  run_time=2.8)
        self.wait(2.4)
