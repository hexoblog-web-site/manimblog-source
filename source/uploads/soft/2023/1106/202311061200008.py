from manim import *

CN = "STLiti"
MONO = "Consolas"
L1 = "第一行：内容中等内容中等"
L2 = "第二行：内容短"
L3 = "第三行：内容较长内容较长内容较长"


class ParaLineSpacing(Scene):
    """行距调节：line_spacing 是数值（float），默认 -1 表示自动行距；它只接受数字。"""

    def construct(self):
        title = VGroup(
            Text("行距调节", font=CN, font_size=31, color=BLUE_B),
            Text("  line_spacing", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.36)
        self.play(FadeIn(title, shift=DOWN * 0.12), run_time=0.6)

        cards = VGroup()
        for sp in (0.0, 1.0, 2.0):
            para = Paragraph(L1, L2, L3, font=CN, font_size=21,
                             line_spacing=sp,
                             t2c={"第一行": RED, "第二行": BLUE, "第三行": GREEN})
            lab = Text("line_spacing=%s" % sp, font=MONO, font_size=15, color=YELLOW)
            frame = RoundedRectangle(corner_radius=0.12, width=4.05, height=3.3,
                                     stroke_color=BLUE, stroke_width=1.8,
                                     fill_color=BLUE, fill_opacity=0.06)
            card = VGroup(frame, para, lab)
            lab.next_to(frame.get_top(), DOWN, buff=0.16)
            para.move_to(frame.get_center() + DOWN * 0.1)
            cards.add(card)
        cards.arrange(RIGHT, buff=0.42).move_to(DOWN * 0.18)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in cards],
                              lag_ratio=0.18), run_time=1.0)

        note = VGroup(
            Text("默认 ", font=CN, font_size=16, color=GRAY_B),
            Text("-1", font=MONO, font_size=16, color=TEAL),
            Text(" = 自动；", font=CN, font_size=16, color=GRAY_B),
            Text("0", font=MONO, font_size=16, color=TEAL),
            Text(" = 行紧贴；越大越松。", font=CN, font_size=16, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).move_to(DOWN * 2.35)
        self.play(FadeIn(note), run_time=0.5)

        warn = Text("0.22.1 只接受数值：传 \"1.5\" 这类字符串会 TypeError",
                    font=CN, font_size=15, color=YELLOW)
        warn.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(warn), run_time=0.5)
        self.wait(2.2)
