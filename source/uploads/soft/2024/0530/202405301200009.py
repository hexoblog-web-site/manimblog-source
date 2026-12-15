from manim import *

CN = "STLiti"
MONO = "Consolas"


class DotRadiusScale(Scene):
    """radius 决定大小；0.08 是默认值。"""

    def construct(self):
        title = Text("radius 决定点有多大", font=CN, font_size=34, color=BLUE_B)
        title.to_edge(UP, buff=0.5)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.8)

        radii = [0.02, 0.04, 0.08, 0.20, 0.44]
        dots = VGroup(*[Dot(radius=r, color=BLUE) for r in radii])
        dots.arrange(RIGHT, buff=1.35).shift(UP * 0.45)

        for d in dots:
            self.play(GrowFromCenter(d), run_time=0.35)
        self.wait(0.5)

        labels = VGroup()
        for d, r in zip(dots, radii):
            rl = Text("r=%.2f" % r, font=MONO, font_size=18, color=WHITE)
            px = Text("%d px" % round(2 * r * 135), font=MONO, font_size=15, color=GREY_B)
            labels.add(VGroup(rl, px).arrange(DOWN, buff=0.14).next_to(d, DOWN, buff=0.45))
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.1) for l in labels], lag_ratio=0.15),
                  run_time=1.2)
        self.wait(0.4)

        mark = SurroundingRectangle(dots[2], color=YELLOW, buff=0.28, stroke_width=3)
        note = Text("0.08 就是默认值", font=CN, font_size=21, color=YELLOW)
        note.next_to(mark, UP, buff=0.35)
        self.play(Create(mark), FadeIn(note, shift=DOWN * 0.1), run_time=0.9)
        self.wait(0.6)

        rule = VGroup(
            Text("像素换算（1080p 下）", font=CN, font_size=20, color=TEAL),
            Text("1 unit = 135 px", font=MONO, font_size=20, color=WHITE),
            Text("DEFAULT_DOT_RADIUS = 0.08   ->   21.6 px", font=MONO, font_size=20, color=WHITE),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(rule, shift=UP * 0.15), run_time=0.8)
        self.wait(2.4)
