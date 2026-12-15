# -*- coding: utf-8 -*-
# 由 docs 文章代码块自动整理：补全导入 / 修复语法 / 包装 Scene，可独立运行。
# 渲染命令：manim -qh -r 1920,1080 --fps 60 <本文件> RateCompare

from manim import *
def head(cn, en):
    t = Text(cn, font="STLiti", font_size=27).to_edge(UP)
    s = Text(en, font="Consolas", font_size=20, color=YELLOW).next_to(t, DOWN, buff=0.10)
    return VGroup(t, s)
def foot(cn):
    return Text(cn, font="STLiti", font_size=20, color=YELLOW).to_edge(DOWN)
class RateCompare(Scene):
    def construct(self):
        self.add(head("速率曲线：同一段位移的四种节奏", "rate_func"))
        labels = ["linear", "smooth", "rush_into", "rush_from"]
        funcs = [linear, smooth, rush_into, rush_from]
        rows = VGroup()
        for lab in labels:
            rows.add(Text(lab, font="Consolas", font_size=20, color=GREY_A))
        rows.arrange(DOWN, buff=0.85, aligned_edge=LEFT).to_edge(LEFT)
        self.add(rows)
        dots = VGroup(*[Dot(color=c, radius=0.14) for c in (BLUE, GREEN, YELLOW, RED)])
        for d, row in zip(dots, rows):
            d.next_to(row, RIGHT, buff=0.5)
        self.add(dots)
        self.play(*[d.animate(rate_func=f).shift(RIGHT * 7)
                    for d, f in zip(dots, funcs)], run_time=4.4)
        self.play(FadeIn(foot("四个点同时出发同时到达，中途快慢完全不同")), run_time=0.4)
        self.wait(1.2)
