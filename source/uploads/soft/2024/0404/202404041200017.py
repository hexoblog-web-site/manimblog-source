from manim import *

CN = "STLiti"
MONO = "Consolas"


class LineVsParagraph(Scene):
    """Text 的子对象是字；Paragraph 的子对象是行。"""

    def construct(self):
        title = VGroup(
            Text("Text", font=MONO, font_size=31, color=BLUE_B),
            Text(" 与 ", font=CN, font_size=29, color=BLUE_B),
            Text("Paragraph", font=MONO, font_size=31, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1).to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        def side(code_cn, demo, count_code, note, x, col):
            box = RoundedRectangle(corner_radius=0.16, width=5.5, height=4.2,
                                   stroke_color=col, stroke_width=2,
                                   fill_color=col, fill_opacity=0.06)
            code = Text(code_cn, font=CN, font_size=15, color=col)
            code.move_to(box.get_top() + DOWN * 0.42)
            demo.move_to(box.get_center() + DOWN * 0.2)
            count = VGroup(
                Text(count_code, font=MONO, font_size=16, color=GREY_A),
                Text(note, font=CN, font_size=16, color=GREY_A),
            ).arrange(RIGHT, buff=0.08).move_to(box.get_bottom() + UP * 0.42)
            return VGroup(box, code, demo, count).move_to(RIGHT * x)

        t = Text("第一行\n第二行", font=CN, font_size=30, line_spacing=1.4)
        p = Paragraph("第一行", "第二行", font=CN, font_size=30, line_spacing=1.4)
        left = side('Text("第一行\\n第二行", font=CN)', t,
                    "len(t) = 6", "  ← 六个字", -3.0, BLUE)
        right = side('Paragraph("第一行", "第二行", font=CN)', p,
                     "len(p) = 2", "  ← 两个行对象", 3.0, TEAL)
        self.play(FadeIn(left, shift=UP * 0.12), FadeIn(right, shift=UP * 0.12),
                  run_time=0.8)
        self.wait(0.6)

        mid = VGroup(
            Text("Text 有 line_spacing，没有 alignment", font=CN,
                 font_size=17, color=GREY_A),
            Text("Paragraph 两个都有", font=CN, font_size=17, color=GREY_A),
        ).arrange(DOWN, buff=0.12).move_to(DOWN * 2.75)
        self.play(FadeIn(mid, shift=UP * 0.08), run_time=0.5)

        tip = Text("一行一段用 Paragraph；单行文本文字用 Text",
                   font=CN, font_size=19, color=YELLOW)
        tip.move_to(DOWN * 3.45)
        self.play(FadeIn(tip, shift=UP * 0.08), run_time=0.5)
        self.wait(2.2)
