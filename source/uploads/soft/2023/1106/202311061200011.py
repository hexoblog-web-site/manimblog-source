from manim import *

CN = "STLiti"
MONO = "Consolas"
L1 = "第一行：内容中等内容中等"
L2 = "第二行：内容短"
L3 = "第三行：内容较长内容较长内容较长"


class ParaAlignment(Scene):
    """对齐方式：alignment 只认 left / right / center；None 等价于 left，justify 静默回退。"""

    def construct(self):
        title = VGroup(
            Text("对齐方式", font=CN, font_size=31, color=BLUE_B),
            Text("  alignment", font=MONO, font_size=22, color=BLUE_B),
        ).arrange(RIGHT, buff=0.12).to_edge(UP, buff=0.36)
        self.play(FadeIn(title, shift=DOWN * 0.12), run_time=0.6)

        guide = DashedLine(UP * 2.15, DOWN * 2.15, color=YELLOW,
                           dash_length=0.16, stroke_width=2).set_opacity(0.85)
        label = Text("alignment = None", font=MONO, font_size=18, color=YELLOW)
        label.move_to(UP * 2.35)

        para = Paragraph(L1, L2, L3, font=CN, font_size=28,
                         line_spacing=0.7,
                         t2c={"第一行": RED, "第二行": BLUE, "第三行": GREEN})
        para.move_to(DOWN * 0.05)
        self.play(FadeIn(label), FadeIn(para, shift=UP * 0.08),
                  FadeIn(guide), run_time=0.8)
        self.wait(0.4)

        for al, anchor in (("left", "left"), ("right", "right"), ("center", "center")):
            new_para = Paragraph(L1, L2, L3, font=CN, font_size=28,
                                 line_spacing=0.7, alignment=al,
                                 t2c={"第一行": RED, "第二行": BLUE, "第三行": GREEN})
            new_para.move_to(DOWN * 0.05)
            new_label = Text("alignment = %s" % al, font=MONO, font_size=18, color=YELLOW)
            new_label.move_to(UP * 2.35)
            if anchor == "center":
                gx = 0.0
            elif anchor == "left":
                gx = float(new_para.get_left()[0])
            else:
                gx = float(new_para.get_right()[0])
            self.play(FadeTransform(para, new_para),
                      FadeTransform(label, new_label),
                      guide.animate.move_to([gx, 0, 0]), run_time=0.9)
            para, label = new_para, new_label
            self.wait(0.7)

        tip = VGroup(
            Text("None 与 ", font=CN, font_size=15, color=GRAY_B),
            Text("left", font=MONO, font_size=15, color=GRAY_B),
            Text(" 落点相同；", font=CN, font_size=15, color=GRAY_B),
            Text("justify", font=MONO, font_size=15, color=GRAY_B),
            Text(" 会静默回退到左对齐", font=CN, font_size=15, color=GRAY_B),
        ).arrange(RIGHT, buff=0.04).to_edge(DOWN, buff=0.42)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(1.6)
