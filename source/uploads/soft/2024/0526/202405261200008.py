from manim import *

CN = "STLiti"
MONO = "Consolas"


class ArrowRatioLab(Scene):
    """三个比例参数的正确取值区间，以及 ratio 是上限这件事。"""

    def construct(self):
        title = Text("三个比例参数", font=CN, font_size=36, color=BLUE_B)
        title.to_edge(UP, buff=0.38)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        xs = [-4.3, 0.4, 4.8]
        cols = []

        # ① buff
        c1 = VGroup()
        for b in (0, 0.25, 0.5, 0.75):
            a = Arrow(ORIGIN, 2.5 * RIGHT, buff=b, color=YELLOW)
            a.shift(LEFT * 5.55 + UP * 0)
            c1.add(a)
        # ② 线宽上限
        c2 = VGroup()
        for r in (0.5, 1, 2, 4):
            a = Arrow(ORIGIN, 2.5 * RIGHT, stroke_width=18,
                      max_stroke_width_to_length_ratio=r, color=GREEN)
            a.shift(LEFT * 0.85 + UP * 0)
            c2.add(a)
        # ③ 箭头长度上限
        c3 = VGroup()
        for r in (0.04, 0.08, 0.12, 0.16):
            a = Arrow(ORIGIN, 2.5 * RIGHT,
                      max_tip_length_to_length_ratio=r, color=ORANGE)
            a.shift(RIGHT * 3.55 + UP * 0)
            c3.add(a)

        ys = [1.45, 0.57, -0.31, -1.19]
        for col in (c1, c2, c3):
            for a, y in zip(col, ys):
                a.shift(UP * y)

        heads = VGroup(
            Text("buff", font=MONO, font_size=25, color=YELLOW),
            Text("stroke 上限", font=CN, font_size=22, color=GREEN),
            Text("tip 上限", font=CN, font_size=22, color=ORANGE),
        )
        for h, x in zip(heads, xs):
            h.move_to(RIGHT * x + UP * 2.12)
        vals = VGroup(
            VGroup(*[Text("%.2f" % b, font=MONO, font_size=19, color=GREY_A) for b in (0, 0.25, 0.5, 0.75)]),
            VGroup(*[Text("%.1f" % r, font=MONO, font_size=19, color=GREY_A) for r in (0.5, 1, 2, 4)]),
            VGroup(*[Text("%.2f" % r, font=MONO, font_size=17, color=GREY_B) for r in (0.04, 0.08, 0.12, 0.16)]),
        )
        for vg, col, xv in zip(vals, (c1, c2, c3), (-2.75, 1.95, 6.15)):
            for v, a in zip(vg, col):
                v.move_to(RIGHT * xv + UP * a.get_center()[1], aligned_edge=LEFT)

        self.play(FadeIn(heads), run_time=0.6)
        for col in (c1, c2, c3):
            self.play(LaggedStart(*[Create(a) for a in col], lag_ratio=0.2), run_time=1.5)
        self.play(FadeIn(vals), run_time=0.6)
        self.wait(1.0)

        # ratio 是上限，不是比例
        self.play(FadeOut(vals), FadeOut(heads), FadeOut(c1), FadeOut(c2), FadeOut(c3), run_time=0.6)
        warp = Text("ratio 只是上限：tip 最长 0.35，再大也封顶", font=CN, font_size=22, color=TEAL)
        warp.move_to(UP * 1.55)
        self.play(FadeIn(warp), run_time=0.6)

        demo = VGroup()
        for r in (0.05, 0.12, 0.25, 0.40):
            a = Arrow(ORIGIN, 3.6 * RIGHT, max_tip_length_to_length_ratio=r, color=RED_B)
            tag = Text("ratio=%.2f" % r, font=MONO, font_size=19, color=GREY_B)
            tag.next_to(a, LEFT, buff=0.25)
            demo.add(VGroup(tag, a))
        demo.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(DOWN * 0.35 + RIGHT * 0.35)

        self.play(*[Create(d) for d in demo], run_time=1.8)
        same = Text("四支箭头一样大：全被 0.35 压住", font=CN, font_size=21, color=RED_B)
        same.next_to(demo, DOWN, buff=0.42)
        self.play(FadeIn(same, shift=UP * 0.1), run_time=0.6)
        self.wait(2.4)
