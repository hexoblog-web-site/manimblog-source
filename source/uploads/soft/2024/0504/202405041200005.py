from manim import *

CN = "STLiti"
MONO = "Consolas"


class FontSizeRuler(Scene):
    """font_size 是个倍数：48 对应 0.462 高，翻倍就翻倍。"""

    def construct(self):
        title = VGroup(
            Text("font_size", font=MONO, font_size=34, color=BLUE_B),
            Text(" 只管大小，不管字形", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.16)
        title.to_edge(UP, buff=0.34)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        base_y = -0.95
        ground = DashedLine(
            LEFT * 6.5 + UP * base_y, RIGHT * 6.5 + UP * base_y,
            color=GREY_D, stroke_width=1.6, dash_length=0.16,
        )
        self.play(Create(ground), run_time=0.6)

        specs = [(24, 0.231, -4.9), (48, 0.462, -0.5), (96, 0.924, 3.9)]
        cols = [TEAL, GREEN, ORANGE]
        act1 = VGroup(ground)

        for (fs, h, x), col in zip(specs, cols):
            ch = Text("中", font=CN, font_size=fs, color=col)
            ch.move_to(RIGHT * x + UP * base_y, aligned_edge=DOWN)
            lab = Text("font_size=%d" % fs, font=MONO, font_size=17, color=col)
            lab.next_to(ch, UP, buff=0.22)
            hlab = Text("h = %.3f" % h, font=MONO, font_size=16, color=GREY_A)
            hlab.move_to(RIGHT * x + UP * (base_y - 0.42))
            bar = Line(
                RIGHT * (ch.get_left()[0] - 0.22) + UP * base_y,
                RIGHT * (ch.get_left()[0] - 0.22) + UP * (base_y + h),
                color=col, stroke_width=2.5,
            )
            g = VGroup(ch, lab, hlab, bar)
            act1.add(g)
            self.play(FadeIn(ch, shift=UP * 0.1), FadeIn(lab), FadeIn(hlab),
                      Create(bar), run_time=0.55)

        rule = Text("height = font_size x 0.00963", font=MONO, font_size=19,
                    color=YELLOW)
        rule.move_to(DOWN * 1.95)
        self.play(FadeIn(rule, shift=UP * 0.1), run_time=0.6)

        note = Text("字号翻一倍，高度也正好翻一倍 —— 它俩是线性的", font=CN,
                    font_size=19, color=TEAL)
        note.move_to(DOWN * 2.68)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.4)

        # 反过来用：直接给高度
        self.play(FadeOut(act1), FadeOut(rule), FadeOut(note), run_time=0.6)

        fit = Text("中", font=CN, height=2.0, color=PURPLE)
        fit.move_to(LEFT * 1.3 + DOWN * 0.45)

        brace = DoubleArrow(fit.get_corner(UL) + LEFT * 0.3,
                            fit.get_corner(DL) + LEFT * 0.3,
                            color=PURPLE, buff=0, stroke_width=2.5, tip_length=0.18)
        bl = Text("height=2.0", font=MONO, font_size=17, color=PURPLE)
        bl.next_to(brace, LEFT, buff=0.16)

        self.play(FadeIn(fit, scale=0.92), run_time=0.8)
        self.play(GrowArrow(brace), FadeIn(bl), run_time=0.7)

        tip = VGroup(
            Text("不给 font_size 也能定大小", font=CN, font_size=20, color=TEAL),
            Text("排完再整体缩放到这个高度", font=CN, font_size=20, color=GREY_A),
            Text("字形的比例是矢量缩放，不会糊", font=CN, font_size=17, color=GREY_B),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        tip.move_to(RIGHT * 2.75 + DOWN * 0.45)
        self.play(FadeIn(tip, shift=RIGHT * 0.1), run_time=0.7)

        conv = VGroup(
            Text("height=2.0", font=MONO, font_size=19, color=YELLOW),
            Text(" 约等于 ", font=CN, font_size=19, color=YELLOW),
            Text("font_size=208", font=MONO, font_size=19, color=YELLOW),
        ).arrange(RIGHT, buff=0.12)
        conv.move_to(DOWN * 2.5)
        self.play(FadeIn(conv, shift=UP * 0.1), run_time=0.6)
        self.wait(2.2)
