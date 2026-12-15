from manim import *

CN = "STLiti"
MONO = "Consolas"

LINES = ("第一行：内容中等内容中等", "第二行：内容短", "第三行：内容较长内容较长内容较长")


class TextParamsDemo(Scene):
    """Paragraph 的内部 Text 接收 kwargs，所以 Text 的样式参数都能用。"""

    def construct(self):
        title = VGroup(
            Text("继承的参数", font=CN, font_size=31, color=BLUE_B),
            Text("  t2c / t2g", font=MONO, font_size=26, color=BLUE_B),
        ).arrange(RIGHT, buff=0.14).to_edge(UP, buff=0.32)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.7)

        src = Text("self.lines_text = Text(lines_str, line_spacing=line_spacing, **kwargs)",
                   font=MONO, font_size=14, color=GREY_A)
        src.move_to(UP * 2.3)
        self.play(FadeIn(src, shift=UP * 0.08), run_time=0.5)

        def card(label_code, label_cn, para, x, col):
            box = RoundedRectangle(corner_radius=0.16, width=5.55, height=3.4,
                                   stroke_color=col, stroke_width=2,
                                   fill_color=col, fill_opacity=0.06)
            code = Text(label_code, font=MONO, font_size=17, color=col)
            cn = Text(label_cn, font=CN, font_size=16, color=GREY_A)
            head = VGroup(code, cn).arrange(DOWN, buff=0.08)
            head.move_to(box.get_top() + DOWN * 0.38)
            para.move_to(box.get_center() + DOWN * 0.45)
            return VGroup(box, head, para).move_to(RIGHT * x + DOWN * 0.15)

        p1 = Paragraph(*LINES, font=CN, font_size=22,
                       t2c={"第一行": RED, "第二行": BLUE, "第三行": GREEN})
        p2 = Paragraph(*LINES, font=CN, font_size=22,
                       t2g={"内容中等": (BLUE, GREEN),
                            "内容短": (GREEN, YELLOW),
                            "内容较长": (RED, BLUE)})
        left = card("t2c={...}", "按子串改颜色", p1, -3.05, TEAL)
        right = card("t2g={...}", "按子串做渐变", p2, 3.05, PURPLE)
        self.play(FadeIn(left, shift=UP * 0.12), FadeIn(right, shift=UP * 0.12),
                  run_time=0.8)
        self.wait(0.8)

        note = VGroup(
            Text("中文必须显式写 ", font=CN, font_size=17, color=YELLOW),
            Text('font="STLiti"', font=MONO, font_size=17, color=YELLOW),
            Text("，否则会变成白色方块", font=CN, font_size=17, color=YELLOW),
        ).arrange(RIGHT, buff=0.06).move_to(DOWN * 3.05)
        self.play(FadeIn(note, shift=UP * 0.08), run_time=0.5)
        self.wait(2.2)
