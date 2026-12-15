# -*- coding: utf-8 -*-
# 065 支2：只重渲改动部分，靠的是逐 play 哈希缓存，不是 section
# 渲染：manim -qh -r 1920,1080 --fps 60 <本文件> CacheTruth

from manim import *


class CacheTruth(Scene):
    """渲染器对每次 play/wait 算一个哈希，命中已有片段就整段跳过（时间照走）。
    所以局部重渲的粒度是「单个 play」，比 section 细，且默认就开着。"""

    def construct(self):
        title = Text("局部重渲靠谁？", font="STLiti", font_size=34)
        title.to_edge(UP, buff=0.45)
        sub = Text("缓存粒度是单个 play，不是 section", font="STLiti",
                   font_size=24, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.22)
        self.play(Write(title), FadeIn(sub), run_time=1.0)

        # 两个 play 卡片
        def card(idx, code, color):
            box = RoundedRectangle(corner_radius=0.12, width=4.2, height=1.0,
                                   stroke_color=color, stroke_width=2)
            box.set_fill(color, 0.08)
            l1 = Text("Animation %d" % idx, font="Consolas", font_size=20, color=color)
            l2 = Text(code, font="Consolas", font_size=17, color=GREY_A)
            g = VGroup(box, l1, l2)
            l1.move_to(box).shift(UP * 0.22)
            l2.move_to(box).shift(DOWN * 0.22)
            return g

        c0 = card(0, "Create(Circle)", BLUE)
        c1 = card(1, "shift(RIGHT*2)", BLUE)
        pair = VGroup(c0, c1).arrange(RIGHT, buff=0.5).shift(UP * 0.9)
        self.play(FadeIn(pair, shift=UP * 0.2), run_time=0.8)

        # 哈希标签
        h0 = Text("hash a1b2", font="Consolas", font_size=17, color=GREY_B)
        h1 = Text("hash c3d4", font="Consolas", font_size=17, color=GREY_B)
        h0.next_to(c0, DOWN, buff=0.22)
        h1.next_to(c1, DOWN, buff=0.22)
        self.play(FadeIn(h0), FadeIn(h1), run_time=0.6)
        self.wait(0.5)

        # 改动：只改第二个 play 的位移
        act = Text("把 shift 从 2 改成 3", font="STLiti", font_size=24, color=YELLOW)
        act.next_to(pair, UP, buff=0.55)
        self.play(FadeIn(act), run_time=0.6)

        new1 = Text("shift(RIGHT*3)", font="Consolas", font_size=17, color=ORANGE)
        new1.move_to(c1[2])
        self.play(Transform(c1[2], new1), c1[0].animate.set_stroke(ORANGE), run_time=0.8)

        # 结果：0 命中，1 重渲
        ok0 = Text("Using cached", font="Consolas", font_size=18, color=GREEN)
        ok1 = Text("Partial", font="Consolas", font_size=18, color=RED)
        ok0.next_to(h0, DOWN, buff=0.18)
        ok1.next_to(h1, DOWN, buff=0.18)
        self.play(FadeIn(ok0, shift=DOWN * 0.1), FadeIn(ok1, shift=DOWN * 0.1), run_time=0.7)

        c0[0].set_stroke(GREEN, 3)
        self.wait(1.2)

        # 对照结论：section 与缓存无关
        line = Line(LEFT * 5.2, RIGHT * 5.2, color=GREY_D, stroke_width=1)
        line.to_edge(DOWN, buff=1.85)

        wrong = Text("附 --save_sections 并不能只渲某段", font="STLiti",
                     font_size=23, color=RED)
        right = Text("它只负责切出分段文件", font="STLiti", font_size=23, color=GREEN)
        wrong.next_to(line, DOWN, buff=0.32)
        right.next_to(wrong, DOWN, buff=0.26)
        self.play(FadeIn(line), FadeIn(wrong), run_time=0.7)
        self.play(FadeIn(right), run_time=0.5)
        self.wait(2.4)
