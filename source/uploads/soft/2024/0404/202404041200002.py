from manim import *

CN = "STLiti"
MONO = "Consolas"


class ParagraphIntro(Scene):
    """一个位置参数就是一行；其余参数原样交给 Text。"""

    def construct(self):
        title = VGroup(
            Text("Paragraph", font=MONO, font_size=34, color=BLUE_B),
            Text(" 多行文本一步到位", font=CN, font_size=30, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        sig = Text("Paragraph(*text, line_spacing=-1, alignment=None)",
                   font=MONO, font_size=18, color=YELLOW)
        sig.move_to(UP * 2.25)
        sig_label = Text("构造器签名", font=CN, font_size=16, color=GREY_A)
        sig_label.next_to(sig, UP, buff=0.14)
        self.play(FadeIn(sig_label), FadeIn(sig, shift=UP * 0.1), run_time=0.6)

        feats = VGroup()
        for txt, col in [
            ("每个字符串单独成行", TEAL),
            ("line_spacing 管行距", BLUE),
            ("alignment 管对齐", PURPLE),
        ]:
            box = RoundedRectangle(corner_radius=0.15, width=3.75, height=0.85,
                                   stroke_color=col, stroke_width=2,
                                   fill_color=col, fill_opacity=0.08)
            label = Text(txt, font=CN, font_size=18, color=col)
            label.move_to(box.get_center())
            feats.add(VGroup(box, label))
        feats.arrange(RIGHT, buff=0.25).move_to(UP * 1.12)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.12) for f in feats],
                              lag_ratio=0.12), run_time=0.8)

        para = Paragraph(
            "第一行：内容中等内容中等",
            "第二行：内容短",
            "第三行：内容较长内容较长内容较长",
            font=CN, font_size=28, line_spacing=1.2,
            t2c={"第一行": RED, "第二行": BLUE, "第三行": GREEN},
        )
        para.move_to(DOWN * 0.35)
        self.play(FadeIn(para, shift=UP * 0.12), run_time=0.7)

        cmp_line = VGroup(
            Text("len(para) = 3", font=MONO, font_size=17, color=GREY_A),
            Text("   ← 三个行对象", font=CN, font_size=17, color=GREY_A),
        ).arrange(RIGHT, buff=0.08).next_to(para, DOWN, buff=0.28)
        self.play(FadeIn(cmp_line, shift=UP * 0.08), run_time=0.5)

        tip = Text("kwargs 会原样交给 Text，所以颜色和字体参数都能用",
                   font=CN, font_size=18, color=YELLOW)
        tip.move_to(DOWN * 2.65)
        self.play(FadeIn(tip, shift=UP * 0.1), run_time=0.5)
        self.wait(2.4)
