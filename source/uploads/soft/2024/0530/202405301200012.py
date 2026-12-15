from manim import *

CN = "STLiti"
MONO = "Consolas"


class DotColorOpacity(Scene):
    """color / fill_opacity / stroke_width 三行对比。"""

    def construct(self):
        title = Text("三种改外观的方式", font=CN, font_size=34, color=BLUE_B)
        title.to_edge(UP, buff=0.45)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.8)

        # 第一行：color
        r1 = VGroup(*[Dot(radius=0.3, color=c) for c in [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]])
        r1.arrange(RIGHT, buff=0.75).shift(UP * 1.75)
        l1 = Text("color", font=MONO, font_size=24, color=WHITE)
        l1.next_to(r1, LEFT, buff=0.55)

        # 第二行：fill_opacity
        ops = [1.0, 0.75, 0.5, 0.25, 0.0]
        r2 = VGroup(*[Dot(radius=0.3, color=TEAL, fill_opacity=o) for o in ops])
        r2.arrange(RIGHT, buff=0.75).shift(DOWN * 0.05)
        l2 = Text("fill_opacity", font=MONO, font_size=24, color=TEAL)
        l2.next_to(r2, LEFT, buff=0.55)

        # 第三行：stroke_width
        sws = [0, 4, 10, 18, 30]
        r3 = VGroup(*[Dot(radius=0.3, color=PINK, stroke_width=w, stroke_color=WHITE) for w in sws])
        r3.arrange(RIGHT, buff=0.75).shift(DOWN * 1.85)
        l3 = Text("stroke_width", font=MONO, font_size=24, color=PINK)
        l3.next_to(r3, LEFT, buff=0.55)

        self.play(FadeIn(l1), LaggedStart(*[GrowFromCenter(d) for d in r1], lag_ratio=0.12), run_time=1.3)
        vals1 = VGroup(*[Text(c, font=MONO, font_size=16, color=GREY_B)
                         for c in ["RED", "ORANGE", "YELLOW", "GREEN", "BLUE", "PURPLE"]])
        for v, d in zip(vals1, r1):
            v.next_to(d, DOWN, buff=0.2)
        self.play(FadeIn(vals1), run_time=0.5)
        self.wait(0.4)

        self.play(FadeIn(l2), LaggedStart(*[GrowFromCenter(d) for d in r2], lag_ratio=0.12), run_time=1.2)
        vals2 = VGroup(*[Text("%.2f" % o, font=MONO, font_size=16, color=GREY_B) for o in ops])
        for v, d in zip(vals2, r2):
            v.next_to(d, DOWN, buff=0.2)
        self.play(FadeIn(vals2), run_time=0.5)
        self.wait(0.4)

        self.play(FadeIn(l3), LaggedStart(*[GrowFromCenter(d) for d in r3], lag_ratio=0.12), run_time=1.2)
        vals3 = VGroup(*[Text("%d" % w, font=MONO, font_size=16, color=GREY_B) for w in sws])
        for v, d in zip(vals3, r3):
            v.next_to(d, DOWN, buff=0.2)
        self.play(FadeIn(vals3), run_time=0.5)
        self.wait(1.2)

        tip = Text("描边内外各占一半，width 却量不出来", font=CN, font_size=20, color=ORANGE)
        tip.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(tip, shift=UP * 0.12), run_time=0.8)
        self.wait(2.0)
