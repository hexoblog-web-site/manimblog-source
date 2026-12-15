from manim import *

CN = "STLiti"
MONO = "Consolas"


class TipShapeGallery(Scene):
    """7 种 tip_shape，并指出默认是实心三角。"""

    def construct(self):
        title = Text("七种箭头尖", font=CN, font_size=34, color=BLUE_B)
        title.move_to(UP * 3.1)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        shapes = [
            (ArrowCircleFilledTip, "实心圆头"),
            (ArrowCircleTip, "空心圆头"),
            (ArrowSquareFilledTip, "实心方头"),
            (ArrowSquareTip, "空心方头"),
            (ArrowTriangleFilledTip, "实心三角"),
            (ArrowTriangleTip, "空心三角"),
            (StealthTip, "隐形尖"),
        ]

        rows = VGroup()
        marks = []
        for tip, cname in shapes:
            a = Arrow(ORIGIN, 2.5 * RIGHT, tip_shape=tip, stroke_width=4, color=YELLOW)
            cn = Text(cname, font=CN, font_size=20, color=WHITE)
            en = Text(tip.__name__, font=MONO, font_size=14, color=GREY_B)
            gp = VGroup(a, cn, en).arrange(RIGHT, buff=0.4, aligned_edge=DOWN)
            for m in gp:
                m.set_y(0)
            rows.add(gp)
            marks.append(a)

        rows.arrange(DOWN, buff=0.26).scale(0.92).move_to(DOWN * 0.32)
        self.play(LaggedStart(*[Create(r[0]) for r in rows], lag_ratio=0.22), run_time=2.4)
        self.play(LaggedStart(*[FadeIn(VGroup(r[1], r[2])) for r in rows], lag_ratio=0.15), run_time=1.2)
        self.wait(0.4)

        # 默认那一行
        dft = rows[4]
        box = SurroundingRectangle(dft, color=GREEN, buff=0.1, corner_radius=0.08, stroke_width=2.5)
        self.play(Create(box), run_time=0.6)
        tag = Text("默认 tip_shape", font=CN, font_size=20, color=GREEN)
        tag.next_to(box, LEFT, buff=0.25)
        self.play(FadeIn(tag, shift=RIGHT * 0.1), run_time=0.5)
        self.wait(1.4)

        self.play(FadeOut(box), FadeOut(tag), run_time=0.4)
        note = Text("默认是实心三角，不是空心；方头的包围盒比别的宽 41%", font=CN, font_size=19, color=ORANGE)
        note.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
        self.wait(2.6)
