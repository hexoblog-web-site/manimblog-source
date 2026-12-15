# -*- coding: utf-8 -*-
"""lag_ratio：AnimationGroup 内错开；play(..., lag_ratio=) 只是 setattr，不错开。"""
from manim import *


def cn(txt, size=18, color=WHITE):
    return Text(txt, font="STLiti", font_size=size, color=color)


def mono(txt, size=18, color=YELLOW):
    return Text(txt, font="Consolas", font_size=size, color=color)


def cap(code, text, color=YELLOW):
    return VGroup(mono(code, 18, color), cn(text, 17, color)).arrange(
        DOWN, buff=0.08).to_edge(DOWN, buff=0.26)


class LagRatioStagger(Scene):
    def construct(self):
        title = cn("lag_ratio：只在动画组内部错开", 28).to_edge(UP, buff=0.32)
        self.play(FadeIn(title), run_time=0.5)

        rows = [(1.72, "lag=0", BLUE, "1.0 s"),
                (0.08, "group 0.3", TEAL, "2.8 s"),
                (-1.56, "play 0.3", ORANGE, "1.0 s")]
        heads = VGroup()
        for y, name, col, total in rows:
            heads.add(mono(name, 17, col).move_to([-6.2, y, 0]))
            heads.add(mono(total, 18, col).move_to([3.15, y, 0]))
        grid = []
        for r, (y, _, col, _) in enumerate(rows):
            line = []
            for i in range(7):
                sq = Square(side_length=0.58, fill_color=col, fill_opacity=0.85,
                            stroke_color=col, stroke_width=2)
                sq.move_to([-5.2 + i * 1.1, y, 0])
                line.append(sq)
            grid.append(line)
        self.play(FadeIn(heads), run_time=0.6)

        c0 = cap("7 squares / row, same run_time=1",
                 "三行方块完全一样，只有 lag_ratio 的来历不同")
        self.play(FadeIn(c0), run_time=0.4)

        self.play(AnimationGroup(*[FadeIn(s) for s in grid[0]], lag_ratio=0))
        self.wait(0.5)
        self.play(AnimationGroup(*[FadeIn(s) for s in grid[1]], lag_ratio=0.3))
        self.wait(0.5)
        c1 = cap("self.play(*anims, lag_ratio=0.3)",
                 "第三行照着原稿的写法：方块仍然同时出现，1.0 秒结束")
        self.play(FadeOut(c0), FadeIn(c1), run_time=0.5)
        self.play(*[FadeIn(s) for s in grid[2]], lag_ratio=0.3, run_time=1.0)
        self.wait(0.5)

        c2 = cap("total = r * (1 + (n-1) * lag_ratio)",
                 "7 个 1 秒动画、lag_ratio=0.3：1 + 6*0.3 = 2.8 秒", TEAL_C)
        self.play(FadeOut(c1), FadeIn(c2), run_time=0.5)
        self.wait(2.0)
